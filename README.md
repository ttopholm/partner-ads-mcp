# partner-ads-mcp

Uofficiel MCP-server til [Partner-ads](https://www.partner-ads.com)' XML-udtræk for affiliates. Den kan kun læse data.

Kræver [uv](https://docs.astral.sh/uv/) og din unikke key fra *Dataudtræk / API* på partner-ads.com.

## Installation i Claude Code

```
/plugin marketplace add ttopholm/partner-ads-mcp
/plugin install partner-ads@partner-ads-mcp
```

Claude spørger efter nøglen, når pluginet aktiveres.

## Andre MCP-klienter

```json
"partner-ads": {
  "command": "uv",
  "args": ["run", "--script", "/sti/til/partner_ads_mcp.py"],
  "env": { "PARTNER_ADS_KEY": "din-nøgle" }
}
```

## Værktøjer

| Værktøj | Data |
|---|---|
| `saldo` | Saldo og forventet udbetaling |
| `indtjening_overblik`, `indtjening_periode` | Samlet indtjening |
| `programstatistik` | Klik, leads, salg og beløb pr. program |
| `salg`, `annulleringer` | Enkelte salg/leads og annulleringer |
| `klik` | Enkelte klik de sidste 40 dage |
| `soeg_programmer`, `program_detaljer` | Programmer, satser og regler |
| `nyheder` | Nye, lukkede og ændrede programmer |

Partner-ads afviser hyppige hentninger af programlisten, så den gemmes i 6 timer i `~/.cache/partner-ads-mcp`.

## Test

```
uv run --script test_partner_ads_mcp.py
```
