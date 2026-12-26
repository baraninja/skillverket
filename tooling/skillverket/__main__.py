# SPDX-License-Identifier: Apache-2.0
"""Kommandorad: python -m tooling.skillverket <kommando>."""
import argparse
import sys


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    passthrough = {"eval": "evaluate", "eval-archive": "testdata", "model-compare": "modelcompare", "local-bench": "localbench", "geodata": "geodata", "m365-check": "m365check", "demos": "demos", "deploy-prepare": "deploy", "publish-check": "publish_check",
                   "eval-provenance": "evalmeta", "eval-stats": "evalstats", "case-audit": "caseaudit",
                   "activation": "activation", "judge-selftest": "judgecheck:main_selftest", "judge-calibrate": "judgecheck:main_calibrate"}
    if argv and argv[0] in passthrough:  # kommandon med egna flaggor
        import importlib
        modname, _, fn = passthrough[argv[0]].partition(":")
        mod = importlib.import_module(f".{modname}", __package__)
        return getattr(mod, fn or "main")(argv[1:])
    p = argparse.ArgumentParser(prog="skillverket", description="Skillverkets bygg- och kvalitetsverktyg")
    sub = p.add_subparsers(dest="cmd", required=True)
    sub.add_parser("validate", help="Strukturell validering av skills, källor och register")
    b = sub.add_parser("build", help="Generera register, plattformspaket och webbplats")
    b.add_argument("--channel", choices=["stable", "experimental"], default="stable")
    b.add_argument("--only", choices=["registry", "packages", "website"], default=None)
    sub.add_parser("scan", help="Säkerhetsskanning")
    e = sub.add_parser("eval", help="Funktionella och jämförande tester")
    e.add_argument("args", nargs=argparse.REMAINDER)
    sub.add_parser("eval-archive", help="Packa råfiler från jämförande tester för GitHub-release (--tag testdata-ÅÅÅÅ-MM-DD)")
    sub.add_parser("model-compare", help="Jämför modeller över råfiler från eval (andelar med konfidensintervall, McNemar, resursåtgång)")
    sub.add_parser("eval-provenance", help="Är en råfil jämförbar med dagens testfall och bedömarprompter? (kontrollsummor)")
    sub.add_parser("eval-stats", help="Effektstorlekar, konfidensintervall, MDE och FDR för en eller flera råfiler")
    sub.add_parser("case-audit", help="Granska testfall: krav som kanske bara framgår av skillen")
    sub.add_parser("judge-selftest", help="Självtest av AI-bedömaren med konstruerade svar (kör --dry-run först)")
    sub.add_parser("activation", help="Aktiveringstester: väljs rätt skill? (check, facit, run, report)")
    sub.add_parser("judge-calibrate", help="Blindat granskningsunderlag och överensstämmelse mellan bedömare och människor")
    sub.add_parser("local-bench", help="Benchmark av lokal OpenAI-kompatibel server (oMLX): hastighet, minne, kontext, stabilitet")
    sub.add_parser("check-reproducible", help="Bygg två gånger och jämför kontrollsummor")
    sub.add_parser("geodata", help="Generera svenska geodata i shared/assets/geodata från SCB:s filer")
    sub.add_parser("m365-check", help="Validera M365-app-paket (mot Microsofts scheman om de anges)")
    sub.add_parser("demos", help="Kör skillsens demonstrationer och rendera förhandsvisningar till galleriet")
    sub.add_parser("publish-check", help="Samlad publiceringskontroll inför publik release (blockerare, väsentliga, fortsatt)")
    sub.add_parser("deploy-prepare", help="Förbered byggd webbplats för Cloudflare (headers, robots, exponeringskontroll)")
    a = p.parse_args(argv)

    if a.cmd == "validate":
        from .validate import run
        rep = run()
        return 1 if rep.errors else 0
    if a.cmd == "scan":
        from . import core, security
        n = 0
        for s in core.discover_skills():
            for f in security.scan_skill(s.path):
                print(f"{f.severity.upper():8} {s.rel()}/{f}")
                n += f.severity == "error"
        return 1 if n else 0
    if a.cmd == "build":
        from .build import build
        return build(channel=a.channel, only=a.only)
    if a.cmd == "check-reproducible":
        from .build import check_reproducible
        return check_reproducible()
    if a.cmd == "eval":
        from .evaluate import main as emain
        return emain(a.args)
    return 0


if __name__ == "__main__":
    sys.exit(main())
