# Klassning av kandidater

| Klass | Använd när |
|---|---|
| `direkt-ateranvandbar` | Tillåten licens på filnivå (MIT, Apache-2.0, CC BY 4.0, CC0), god metod, inga externa beroenden, kräver bara språk/kontext-anpassning. Sällsynt. |
| `ateranvandbar-efter-anpassning` | Tillåten licens, användbar struktur eller metod, men kräver svensk kontext, källor eller borttagning av affärs- eller leverantörsantaganden |
| `metodreferens` | Värdefull som idé eller för metodval, men licens, kvalitet eller kontext gör bearbetning olämplig |
| `teknisk-referens` | Visar format, plattformsfält eller verktyg (t.ex. hur Codex läser skills) |
| `olamplig` | Fel domän, låg kvalitet, kräver kommersiella tjänster eller har allvarliga säkerhetsproblem |
| `ej-tillaten-licens` | Ingen licens, NOASSERTION utan licensfil, NC, eller annan licens som inte tillåter avsedd användning |
| `otillrackligt-verifierad` | Bara trädverifierad, licens eller innehåll ej kontrollerat |

## Licensfält
- `license_spdx`: SPDX-id enligt https://spdx.org/licenses/ eller `NOASSERTION`.
- `license_verified_from`: `api` (endast GitHubs repo-licens), `file` (licensfil läst), `api+file`, `none`.
- CC BY-SA och GPL: notera att de inte kan blandas in i CC BY 4.0-skills (`docs/licensmodell.md`).

## Säkerhetsnoteringar
Ange alltid: antal scripts och vad de gör (stickprov), nätverksanrop, krav på externa tjänster eller nycklar, inbäddade instruktioner riktade till AI-agenter, dolda tecken eller HTML-kommentarer.
