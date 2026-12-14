# SPDX-License-Identifier: Apache-2.0
"""Benchmark för en lokal OpenAI-kompatibel server (oMLX): hastighet, minne, kontextlängd och stabilitet.

Mäter med strömmade svar: tid till första token (förifyllning), avkodningshastighet, total tid, tokens,
serverprocessens minnesavtryck, systemminne och växlingsminne. Kontextprovet lägger ett kontrollord
först i en lång svensk text och frågar efter det sist, så att det syns om modellen faktiskt läste hela
kontexten. Stabilitetsprovet kör samma realistiska uppgift flera gånger i följd och redovisar fel,
spridning och minnesdrift.

  python -m tooling.skillverket local-bench --model Qwen4-35B-A3B-oQ4e-mtp --contexts 2000 8000 16000 32000 \\
      --stability 10 --json docs/testresultat/x.json
"""
from __future__ import annotations

import argparse
import json
import os
import random
import statistics
import time
import urllib.request
from pathlib import Path

from .evaluate import _memory_used_gb, _omlx_footprint_gb, _omlx_url, _swap_used_gb

ROOT = Path(__file__).resolve().parents[2]


def _headers() -> dict:
    h = {"content-type": "application/json"}
    if os.environ.get("OMLX_API_KEY"):
        h["Authorization"] = f"Bearer {os.environ['OMLX_API_KEY']}"
    return h


def stream_chat(model: str, messages: list[dict], max_tokens: int, think: bool, timeout: int = 3600) -> dict:
    body = {"model": model, "messages": messages, "max_tokens": max_tokens, "stream": True,
            "stream_options": {"include_usage": True}, "chat_template_kwargs": {"enable_thinking": think}}
    req = urllib.request.Request(_omlx_url("/v1/chat/completions"), data=json.dumps(body).encode(), headers=_headers())
    t0 = time.time()
    first = None
    text, reasoning, usage, finish = [], [], {}, None
    with urllib.request.urlopen(req, timeout=timeout) as resp:  # noqa: S310 (lokal server)
        for raw in resp:
            line = raw.decode("utf-8", "replace").strip()
            if not line.startswith("data:"):
                continue
            payload = line[5:].strip()
            if payload == "[DONE]":
                break
            try:
                ev = json.loads(payload)
            except json.JSONDecodeError:
                continue
            if ev.get("usage"):
                usage = ev["usage"]
            for ch in ev.get("choices", []):
                d = ch.get("delta", {})
                piece = d.get("content") or ""
                rpiece = d.get("reasoning_content") or d.get("reasoning") or ""
                if (piece or rpiece) and first is None:
                    first = time.time()
                text.append(piece)
                reasoning.append(rpiece)
                finish = ch.get("finish_reason") or finish
    end = time.time()
    out_tok = usage.get("completion_tokens", 0)
    gen_s = (end - first) if first else None
    return {"text": "".join(text), "reasoning_chars": len("".join(reasoning)), "finish_reason": finish,
            "prompt_tokens": usage.get("prompt_tokens"), "completion_tokens": out_tok,
            "ttft_s": round(first - t0, 2) if first else None, "total_s": round(end - t0, 2),
            "prefill_tps": round(usage.get("prompt_tokens", 0) / (first - t0), 1) if first and first > t0 else None,
            "decode_tps": round((out_tok - 1) / gen_s, 1) if gen_s and out_tok > 1 else None,
            "footprint_gb": _omlx_footprint_gb(), "system_memory_gb": _memory_used_gb(), "swap_gb": _swap_used_gb()}


def filler_text() -> str:
    """Svensk sakprosa från repots egna skills (deterministisk ordning)."""
    parts = [p.read_text(encoding="utf-8") for p in sorted((ROOT / "skills").glob("*/*/SKILL.md"))]
    return "\n\n".join(parts)


def context_probe(model: str, target_tokens: int, think: bool, seed: int = 20261214) -> dict:
    rnd = random.Random(seed + target_tokens)
    code = f"{rnd.choice(['blå', 'grön', 'röd', 'gul'])}-{rnd.choice(['räv', 'älg', 'lodjur', 'utter'])}-{rnd.randint(100, 999)}"
    text = filler_text()
    # Grov uppskattning ~3,6 tecken per token för svensk text; den faktiska längden redovisas från servern.
    body = text[: int(target_tokens * 3.6)]
    prompt = (f"Kontrollord: {code}. Kom ihåg kontrollordet.\n\nHär följer ett långt dokument.\n\n{body}\n\n"
              "Slut på dokumentet. Svara bara med kontrollordet som stod allra först, och därefter med rubriken på "
              "dokumentets sista avsnitt.")
    r = stream_chat(model, [{"role": "user", "content": prompt}], 200, think)
    r["target_tokens"] = target_tokens
    r["needle_found"] = code in r["text"]
    r["needle"] = code
    r["text"] = r["text"][:300]
    return r


TASK = ("Du är utredare i en kommun. Skriv en kort konsekvensanalys (högst 400 ord) av att stänga ett bibliotek "
        "på landsbygden två dagar i veckan: nollalternativ, berörda grupper, kostnader, osäkerheter och förslag på uppföljning.")


def stability(model: str, n: int, think: bool) -> dict:
    runs, errors = [], []
    for i in range(n):
        try:
            r = stream_chat(model, [{"role": "system", "content": "Du är en hjälpsam assistent."}, {"role": "user", "content": TASK}], 1200, think)
            r["text"] = r["text"][:200]
            runs.append(r)
        except Exception as e:  # noqa: BLE001 (stabilitetsprovet ska räkna alla fel)
            errors.append(f"{i}: {type(e).__name__}: {str(e)[:200]}")
    tps = [r["decode_tps"] for r in runs if r["decode_tps"]]
    foot = [r["footprint_gb"] for r in runs if r["footprint_gb"]]
    return {"n": n, "ok": len(runs), "errors": errors,
            "decode_tps_median": statistics.median(tps) if tps else None,
            "decode_tps_min": min(tps) if tps else None, "decode_tps_max": max(tps) if tps else None,
            "ttft_median": statistics.median([r["ttft_s"] for r in runs if r["ttft_s"]]) if runs else None,
            "footprint_first_last": [foot[0], foot[-1]] if foot else None,
            "swap_first_last": [runs[0]["swap_gb"], runs[-1]["swap_gb"]] if runs else None,
            "truncated": sum(1 for r in runs if r["finish_reason"] == "length"), "runs": runs}


def main(argv: list[str]) -> int:
    p = argparse.ArgumentParser(prog="skillverket local-bench")
    p.add_argument("--model", required=True)
    p.add_argument("--contexts", type=int, nargs="*", default=[2000, 8000, 16000, 32000])
    p.add_argument("--stability", type=int, default=10)
    p.add_argument("--think", action="store_true")
    p.add_argument("--json", default=None)
    a = p.parse_args(argv)
    res: dict = {"model": a.model, "think": a.think, "base_url": _omlx_url(""), "started": time.strftime("%Y-%m-%d %H:%M:%S"),
                 "idle": {"footprint_gb": _omlx_footprint_gb(), "system_memory_gb": _memory_used_gb(), "swap_gb": _swap_used_gb()}}
    res["warmup"] = stream_chat(a.model, [{"role": "user", "content": "Säg hej på svenska."}], 20, a.think)
    res["contexts"] = []
    for n in a.contexts:
        try:
            r = context_probe(a.model, n, a.think)
        except Exception as e:  # noqa: BLE001
            r = {"target_tokens": n, "error": f"{type(e).__name__}: {str(e)[:300]}"}
        res["contexts"].append(r)
        print(json.dumps({k: v for k, v in r.items() if k != "text"}, ensure_ascii=False), flush=True)
    if a.stability:
        res["stability"] = stability(a.model, a.stability, a.think)
        print(json.dumps({k: v for k, v in res["stability"].items() if k != "runs"}, ensure_ascii=False), flush=True)
    if a.json:
        Path(a.json).write_text(json.dumps(res, ensure_ascii=False, indent=2), encoding="utf-8")
    return 0
