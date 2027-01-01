<div align="center">

<h1>
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/assets/hero-dark.png">
    <img alt="The Subsidy Clock — What climate policy costs Britain through its electricity bills" src="docs/assets/hero-light.png" width="900">
  </picture>
</h1>

**A live public audit measuring what climate policy costs Britain through its electricity bills since 2002.<br>Direct measured ledgers separated from estimated indirect costs. Updated every morning at 05:30 UTC.**

[![Live Site](https://img.shields.io/badge/live-subsidyclock.co.uk-8F2427?style=flat-square)](https://subsidyclock.co.uk)
[![Python](https://img.shields.io/badge/python-3.12%2B-141413?style=flat-square&logo=python&logoColor=white)](pyproject.toml)
[![Licence](https://img.shields.io/badge/code-MIT-1C3554?style=flat-square)](LICENSE)
[![Data](https://img.shields.io/badge/results-CC%20BY%204.0-1C3554?style=flat-square)](https://creativecommons.org/licenses/by/4.0/)

**[Live Dashboard](https://subsidyclock.co.uk) · [Methodology](https://subsidyclock.co.uk/methodology) · [Open Data](https://subsidyclock.co.uk/data) · [Corrections](https://subsidyclock.co.uk/corrections)**

[What is counted](#what-is-counted) · [Quickstart](#quickstart) · [Schemes & sources](#schemes--sources) · [Audit discipline](#audit-discipline) · [About](#about)

<code>uv sync && uv run python -m clocksite build-site</code>

<br><br>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/assets/subsidy-clock-architecture-dark.png">
  <img src="docs/assets/subsidy-clock-architecture-light.png" alt="The Subsidy Clock architecture: model-bill-already-paid produces SHA-256 pinned clock.json daily at 05:30 UTC, verified by clocksite fetch-results, tested, and built into subsidyclock.co.uk" width="900">
</picture>

</div>

<br>

## What is counted

This repository is the **website and static data publisher**. The accounting engine, raw data store, and reconciliation checks live in **[model-bill-already-paid](https://github.com/richardjlyon/bill-already-paid)**, which writes one SHA-256-pinned `clock.json` file every morning; this site refuses any unpinned version.

Two layers are tracked and never invisibly blended:

- **Direct subsidies (measured)** — payments traceable to generators in official settlement data: Contracts for Difference (renewables, including biomass), the Renewables Obligation, Feed-in Tariffs, and wind constraint payments.
- **Indirect costs (estimated)** — system and fiscal costs that settlement data does not attribute to individual generators: Capacity Market, Climate Change Levy and Carbon Price Support, emissions trading (UK/EU ETS), transmission uplift (TNUoS), and balancing uplift (BSUoS). Every attribution rule is published on the [methodology page](https://subsidyclock.co.uk/methodology).

---

## Schemes & sources

| Scheme | Layer | Official source | Cadence |
|---|---|---|---|
| Contracts for Difference | Direct | LCCC data portal | Daily |
| Wind constraints | Direct | Elexon BMRS (history: REF) | Daily |
| Renewables Obligation | Direct | Ofgem annual reports | Annual |
| Feed-in Tariffs | Direct | Ofgem annual reports | Annual |
| Capacity Market | Indirect | LCCC data portal | Monthly |
| CCL & Carbon Price Support | Indirect | HMRC bulletin | Annual |
| Emissions trading (UK/EU ETS) | Indirect | DESNZ trust statement | Annual |
| Transmission (TNUoS) | Indirect | NESO charging statements | Annual |
| Balancing (BSUoS) | Indirect | NESO data portal (history: NAO) | Daily |

---

## Quickstart

Requires Python ≥ 3.12 and [uv](https://docs.astral.sh/uv/).

```bash
uv sync
tools/test.sh                                # standard test suite (~3 seconds)
uv run python -m clocksite fetch-results     # fetch pinned model results into results/
uv run python -m clocksite build-site        # generate site/data/*.json and /data CSVs
cd site && python3 -m http.server
```

---

## Audit discipline

- **Nothing is ever deleted.** Upstream source revisions are stored beside the original and logged in `restatements.csv` at [subsidyclock.co.uk/data](https://subsidyclock.co.uk/data).
- **Mistakes are corrected in public.** Confirmed errors are logged in `changelog.jsonl` and published at [subsidyclock.co.uk/corrections](https://subsidyclock.co.uk/corrections). Found an error? [Open a correction issue](../../issues/new?template=correction.yml).
- **Reconciliation guards run automatically.** Bottom-up totals are cross-checked against official aggregates before a daily build publishes.

---

## About

Built by **Richard Lyon** — energy economist, former energy executive, and author of [*The Energy Trap*](https://richardlyon.net/).

The Subsidy Clock is part of an open-model suite on the GB electricity system alongside **[GB Grid Margin](https://gridmargin.co.uk)** (live reliability), **[GridSim](https://gridsim.co.uk)** (40-year system simulator), and the **[Affordable Energy Report Series](https://richardlyon.net/programmes/affordable-energy/)**.

Published research and essays live at **[richardlyon.net](https://richardlyon.net/)**. For speaking or independent advisory enquiries, see **[richardlyon.net/consulting](https://richardlyon.net/consulting/)**.
