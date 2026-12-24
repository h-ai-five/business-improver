# Business Improver

A Claude Code plugin with 17 specialist agents that look at a small business and propose concrete, testable improvements: offer design, pricing, customer acquisition, sales, sales teams, retention, ads, content and brand, team and operations, people, money and profit, launch, idea finding, business selection, capital and exits, stock and resale, and asset income.

It finds the main constraint first, asks only the specialists that fit, and writes a ranked list of ideas. Each idea has what to do, why it fits, assumptions, expected effect, a test, keep/stop criteria, risks and the knowledge area it comes from.

## Install

In Claude Code:

```
/plugin marketplace add h-ai-five/business-improver
/plugin install business-improver@h-ai-five
```

## Use

Run the commands from the folder where you want to keep your business profiles. Profiles and idea files are written to `businesses/<slug>/` in that folder, never inside the plugin.

| Command | What it does |
|---|---|
| `/business-improver:intake [business name]` | Interviews you and creates or updates the business profile |
| `/business-improver:improve [business] [--all]` | Diagnoses the main constraint, consults the fitting specialists and writes `ideas-YYYY-MM-DD.md` (`--all` asks every specialist) |
| `/business-improver:ask <question>` | Answers one business question using the profile as context |

Anything the profile does not know stays `unknown`; the plugin lists those facts instead of guessing. A small calculator (`scripts/calc.py`, Python 3) checks price changes, customer acquisition cost and lifetime value when the numbers are known.

## Note

The ideas are hypotheses to test, not guarantees. Check legal, tax and contract questions with a professional.

## License

MIT
