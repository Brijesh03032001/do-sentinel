<div align="center">

# DO Sentinel

### Know which streams will run low on oxygen tomorrow, and which sensors you can't trust.

Short-horizon **dissolved-oxygen forecasting** with calibrated uncertainty, **sensor-fault detection** and **alert triage** for stream sensors. Built on public USGS data, evaluated walk-forward with confidence intervals, and honest about what did not work.

[![CI](https://github.com/Brijesh03032001/do-sentinel/actions/workflows/ci.yml/badge.svg)](https://github.com/Brijesh03032001/do-sentinel/actions/workflows/ci.yml)
[![CodeQL](https://github.com/Brijesh03032001/do-sentinel/actions/workflows/codeql.yml/badge.svg)](https://github.com/Brijesh03032001/do-sentinel/actions/workflows/codeql.yml)
![Python 3.11 | 3.12 | 3.13](https://img.shields.io/badge/python-3.11%20%7C%203.12%20%7C%203.13-3776AB)
![mypy](https://img.shields.io/badge/types-mypy%20clean-2a6db2)
![coverage gate](https://img.shields.io/badge/coverage%20gate-%E2%89%A595%25-brightgreen)
[![MIT license](https://img.shields.io/badge/license-MIT-blue)](LICENSE)


</div>

<p align="center">
  <a href="https://brijesh03032001.github.io/do-sentinel/">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="docs/assets/dashboard-dark.png">
      <img src="docs/assets/dashboard.png" width="920" alt="DO Sentinel dashboard: a map of 14 stream sites, the ranked triage queue and, for the selected site, the forecast with its 80% interval">
    </picture>
  </a>
</p>

## See it run
<p align="center">
  <img src="docs/assets/dashboard-demo.gif" width="720" alt="Screen recording of the dashboard in replay mode: stepping and playing through forecast times, selecting sites in the triage queue, changing the miss-to-false-alarm cost ratio, filtering by status, switching to the dark theme and opening the Evidence tab">
</p>

A 40-second recording of the dashboard in replay mode (no API needed). It steps and plays through the forecast times from 11 Sep to 11 Oct, opens several sites from the triage queue, changes the cost of a missed event against a false alert (3:1, 10:1, 30:1) and watches the queue re-rank, filters by status, switches to the dark theme and opens the Evidence tab. The forecast chart shows the 80% interval and, dotted, what actually happened. A full-resolution version is [dashboard-demo.mp4](docs/assets/dashboard-demo.mp4).

To re-record it (needs `pip install playwright && playwright install chromium` and `ffmpeg`):

```bash
python scripts/record_demo.py --out /tmp/demo-raw   # writes a WebM
ffmpeg -i /tmp/demo-raw/*.webm -vf "setpts=PTS/1.4,fps=8,scale=800:-1:flags=lanczos,split[a][b];[a]palettegen=max_colors=64:stats_mode=diff[p];[b][p]paletteuse=dither=none:diff_mode=rectangle" -loop 0 docs/assets/dashboard-demo.gif
```
## Try it in a minute

```bash
git clone https://github.com/Brijesh03032001/do-sentinel && cd do-sentinel
docker compose up --build        # API on :8000, dashboard on :8080
```

Open <http://localhost:8080/?api=http://localhost:8000> for the dashboard (replay mode needs no API) and <http://localhost:8000/docs> for the interactive API documentation. No Docker: `pip install -e ".[dev,serve]" && make serve`.

## What it does

A field team looks after dozens of oxygen sensors on streams. Low oxygen kills fish, and sensors also fail. Every morning the team has to decide which sites need attention in the next 24 hours: a likely low-oxygen event, or a sensor that cannot be trusted. DO Sentinel turns the last weeks of readings into that decision:

| In | Out |
|---|---|
| 15-minute dissolved oxygen, temperature, conductance, turbidity and discharge (and, optionally, weather) | Forecasts at **1, 3, 6, 12 and 24 h** with an 80% interval, the **probability of falling below 5 mg/L within 24 h**, sensor-fault flags, and one action per site: **warning**, **check sensor** or **no action** |

The user, the decision and the success criteria are fixed in [PROBLEM.md](PROBLEM.md), with a scorecard.

## Results

Fourteen sites in 11 states, five years of 15-minute data, one year of out-of-sample testing. Skill is the reduction in mean absolute error against the best simple baseline per site.

> These are the project's shipped evaluation results ([reports/RESULTS.md](reports/RESULTS.md), [MODEL_CARD.md](MODEL_CARD.md)). They are carried over unchanged: this edition did not retrain the models or re-run the evaluation, and the raw training data are not in the repository.

| Question | Answer |
|---|---|
| Do forecasts beat simple baselines? | **Yes.** Weather-free boosting: +19.8% (1 h), +23.4% (3 h), +25.2% (6 h), +18.4% (12 h), +8.4% (24 h). Weather-aware: +24% at 6 h and +14% at 24 h. Blended 50/50 with a pretrained model (Chronos-2): **+31% at 6 h and +16% at 24 h**, better than the baseline at 14 of 14 sites. |
| Are the uncertainty ranges honest? | Raw 80% intervals covered 71 to 76%. After conformal calibration they cover **78 to 79%** (blend, walk-forward: 80.5 to 81.2%). On four pre-registered held-out sites calibrated coverage was 78 to 83%. |
| Is the low-oxygen probability useful? | Up to 6 h, yes: it beats a "current state only" forecaster at about 80% of sites. Not at 24 h. |
| Do forecast-based alerts beat a one-line rule? | On cost at a 10:1 miss:false-alarm ratio, **yes** (0.9 to 1.1 against 3.6 per site-week for "DO < threshold + 0.5 mg/L"). Between the classifier and the interval rule there is no significant difference. |
| Can sensor faults be detected? | Injected spikes 84%, stuck near zero 99%, offsets 65%, flatlines 59%. Slow drift: no. |
| Is the boosting more than a linear model? | Yes, by 4 to 11% MAE at 11 to 13 of 14 sites. |

**Live serving note:** the weather-aware and blend results are walk-forward evaluations. The Render blueprint, `docker-compose.yml`, `make serve` and the monitoring job set `DOSENTINEL_WEATHER=off` and serve the weather-free model, because the free weather endpoint times out from shared hosts (see [OPERATIONS.md](OPERATIONS.md)); the API's own default is on.

### What did not work

- **Slow sensor drift** is detectable only when it is large: a drift reaching about 3 mg/L over two weeks is caught 70 to 90% of the time at one false alarm per 5 to 20 weeks, and anything under 1 mg/L is not detectable from one sensor. A neighbouring sensor within 70 km did not help.
- **The 0.5 alerts/site/week budget does not hold out of sample** (0.4 to 0.7 on average, over 0.5 at 6 to 9 of 14 sites) and is infeasible at the four sites that dip almost nightly. At the other ten, anticipated recall is 0.66 (margin rule) to 0.83 (pooled classifier), with no difference the 14 sites can resolve.
- **A global model across sites**, and predicting percent saturation, were worse than per-site models.
- **Weather** helps 24 h forecasts (+8.6%) but not alerts.

Several early results looked better than they were and were corrected; see "mistakes I caught" in the original [case study](https://brijesh03032001.github.io/do-sentinel/case-study.html).

## How it works

```mermaid
flowchart LR
    usgs[("USGS<br/>15-minute sensors")]
    wx[("Open-Meteo<br/>weather")]

    subgraph offline["Offline: train and calibrate"]
        validate["Validate<br/>range, flatline,<br/>spike, gap flags"] --> features["Leakage-safe<br/>features"]
        features --> models["Per-site quantile GBM<br/>weather and Chronos-2 variants"]
        models --> calibrate["Conformal intervals<br/>Platt probability scaling"]
    end

    bundles[("Model bundles<br/>+ SHA-256 manifest")]

    subgraph online["Online: FastAPI service"]
        api["GET and POST /forecast<br/>/sites, /ready, /metrics"] --> triage["Triage<br/>warning, check sensor, none"]
    end

    subgraph closedloop["Closed loop: GitHub Actions, every 6 h"]
        issue["Issue and score<br/>forecasts"] --> drift["Drift (PSI, CUSUM)<br/>and retrain rule"]
    end

    usgs --> validate
    wx --> features
    calibrate --> bundles
    bundles -->|"hash checked before load"| api
    usgs -->|"live readings"| api
    usgs --> issue
    bundles --> issue
    api -->|"live mode"| dashboard["Dashboard<br/>static, GitHub Pages"]
```

| Stage | What | Code |
|---|---|---|
| Ingest | USGS OGC API; keeps approval status; honours `Retry-After` | `src/dosentinel/ingest/` |
| Validate | range, flatline, spike and gap flags; flags annotate, never alter | `validate.py` |
| Features | leakage-safe lags, rolling and calendar terms, saturation, optional weather | `features.py`, `weather.py` |
| Models | per-site quantile gradient boosting, with and without weather; optional 50/50 blend with Chronos-2; direct "low DO within 24 h" classifier | `models.py`, `blend.py`, `foundation.py`, `direct.py` |
| Calibrate | conformal intervals (of the blend too), Platt probability scaling | `calibration.py`, `blend.py` |
| Decide | cost-derived cutoff on the classifier probability, or on the forecast interval where there is no trained classifier; episode-level scoring against chance; sensor-suspect suppression | `decision.py`, `serving.py` |
| Detect faults | causal detectors, synthetic-fault benchmark with a null experiment | `detect.py`, `faults.py` |
| Serve | typed FastAPI service, integrity-checked model bundles, request IDs, structured logs, Prometheus metrics | `api.py`, `bundles.py`, `schemas.py`, `observability.py` |
| Monitor | forecast log, scoring of matured forecasts, retrain rule; PSI against each site's own year-to-year variability; a six-hourly GitHub Actions job issues, scores and reports | `monitoring.py`, `drift.py`, `monitoring_job.py`, `.github/workflows/monitor.yml` |
| Track | MLflow runs tagged with commit and data hash | `tracking.py` |

Evaluation is chronological and walk-forward; preprocessing, thresholds and calibration are fit only on earlier data; comparisons use identical origins; intervals are cluster bootstraps. Details and every number are in [reports/RESULTS.md](reports/RESULTS.md).

## The dashboard

<table>
<tr>
<td valign="top">

A static page with no third-party requests: D3 and the fonts are vendored with their licences ([docs/assets](docs/assets/README.md)), and the built page opens from the file system as well as from GitHub Pages.

- **Network.** A map of the 14 sites, a ranked triage queue and, for the selected site, the forecast with its 80% interval, the probability of low DO, the recommended action and the sensor checks. **Replay** walks through real forecasts from 11 Sep to 11 Oct against what actually happened; **Live** asks a DO Sentinel API for current USGS readings (`?api=https://your-api`, or `DOSENTINEL_API_URL` when building).
- **Evidence.** Every evaluation chart, each with a table alternative, including the ones that show what did not work.
- **Usable by everyone.** Keyboard operable (arrow keys step through time, Space plays), light and dark themes, a link that restores the exact view, CSV export of the queue and of each forecast, no layout overflow from 360 to 1440 px.
- **Measured** (Lighthouse, mobile preset, local server with gzip and cache headers like GitHub Pages, median of three runs): performance **99**, accessibility **100**, best practices **100**, SEO **100**; the original page scored 93, 97, 96 and 90 under the same conditions. axe-core finds no violations in 40 page states (desktop and mobile, light and dark).

</td>
<td valign="top">

<img src="docs/assets/dashboard-mobile.png" width="230" alt="The dashboard on a phone: header, replay controls and the four status counts">

</td>
</tr>
</table>

## The API

| Route | What it returns |
|---|---|
| `GET /forecast/{site_id}` | Forecast from live USGS data |
| `POST /forecast/{site_id}` | Forecast from a series you supply (needs no USGS access) |
| `GET /sites`, `GET /sites/{site_id}` | The served sites, and the provenance of one site's model (dates, horizons, forecasters, SHA-256) |
| `GET /drift/{site_id}`, `GET /monitor/{site_id}` | Input and output drift; scoring of logged forecasts and the retrain rule |
| `GET /health`, `GET /ready`, `GET /metrics` | Liveness; readiness (a bundle loads, manifest intact, library versions match); Prometheus metrics |

Nine operations, 19 schemas, every error documented: the generated [OpenAPI](http://localhost:8000/docs) (served by your own instance) is the reference.

```bash
curl -s localhost:8000/forecast/USGS-01654500 | jq '{site_id, as_of, latest_do_mgL, forecasts: .forecasts[:2], p_low_do_within_24h, action, reason}'
```

A real response, trimmed and rounded:

```jsonc
{
  "site_id": "USGS-01654500",
  "as_of": "2026-12-21T07:45:00+00:00",
  "latest_do_mgL": 11.7,
  "forecasts": [
    { "horizon_h": 1, "median_mgL": 11.69, "low_mgL": 11.59, "high_mgL": 11.80 },
    { "horizon_h": 3, "median_mgL": 11.68, "low_mgL": 11.59, "high_mgL": 11.92 }
  ],
  "p_low_do_within_24h": 0.0008,   // calibrated probability of DO < 5 mg/L within 24 h
  "action": "none",                // "warning", "maintenance" (check sensor) or "none"
  "reason": "no action"
}
```

Failures all share one body, and its `request_id` is the `X-Request-ID` response header and the key in the logs:

```json
{"detail": "no model bundle for site USGS-00000000", "code": "model_not_found", "request_id": "37275b9a6c9c42a6a7c800e46a80890c"}
```

## Engineering

Measured on 2026-12-21; each row says how to reproduce it.

| | Result | Reproduce |
|---|---|---|
| Tests | 333 passed, 3 skipped (the optional `foundation` and `tracking` extras are not installed), in about 30 s | `make test` |
| Coverage | 99.3% with branch measurement; CI fails below 95% | `make cov` |
| Static types | mypy: no issues in 27 source files; the package ships `py.typed` | `make typecheck` |
| Lint | ruff with bugbear, pyupgrade, bandit, simplify, perflint and more | `make lint` |
| Dependencies | `pip-audit` finds no known vulnerabilities in the pinned runtime | `make audit` |
| Image | 857 MB, non-root (uid 10001), health check on `/ready` | `make docker` |
| End to end | The smoke test passes against the container: readiness, model provenance, a forecast, the error envelope, no payload echo, metrics | `make smoke` |
| Latency | `POST /forecast`: p50 73 to 89 ms, p95 116 to 198 ms over five runs of 100 calls (one worker, one client, a laptop with other programs running, a 30-day series, no call to USGS) | `make bench` |
| The quality gates | lint, types, tests with the coverage gate, and the model manifest check, in one command | `make check` |

CI (GitHub Actions) runs lint and types, the tests on Python 3.11, 3.12 and 3.13, the production pins, and a Docker build with the smoke test; CodeQL, a weekly dependency audit, Dependabot and a tag-driven release workflow sit beside it.

### Decisions that matter

- **Model files are pickles, so they are verified.** `models/MANIFEST.json` holds each bundle's SHA-256 and the library versions it was written with. The API checks the hash before it unpickles anything and reports a scikit-learn mismatch as `503 model_incompatible` with the fix. It is an integrity check, not a signature ([OPERATIONS.md](OPERATIONS.md#model-integrity)).
- **Errors never leak.** One envelope for every failure, validation errors do not echo the request, client addresses and query strings are never logged, and metrics are labelled by route template so a scanner cannot create unbounded series.
- **Readiness is not liveness.** A deployment with the wrong scikit-learn is up but not ready, and says why.
- **Leakage is tested, not assumed.** Every forecaster and feature set has a test that fails if the future reaches the past.

## What's new in this edition

This repository is an extended edition of DO Sentinel (see [Origins and credits](#origins-and-credits)). The forecasting science and its evaluation are the original project's; everything in this table was added here. Baselines were measured on the original code.

| Area | Before | Now |
|---|---|---|
| Install path | `pip install -e ".[dev,serve]"` resolved scikit-learn 1.9, which cannot read the shipped bundles: **every forecast returned HTTP 500** (only Docker worked) | scikit-learn is bounded to `<1.9`; a mismatch is a clear `503` with the fix |
| API contract | 6 operations, no typed responses, 4 schemas | 9 operations, every JSON route typed, 19 schemas, errors documented, one error envelope, request IDs, `Server-Timing` |
| Operability | liveness (`/health`) | plus `/ready`, `/metrics` (Prometheus), `/sites/{id}` provenance, JSON logs |
| Model files | loaded without checks | SHA-256 manifest verified before unpickling; library compatibility checks; `scripts/make_model_manifest.py` |
| Tests | 163 passed | 333 passed, with contract, integrity, observability, dashboard-build and edge-case tests, plus a previously untested-module sweep |
| Coverage | 91% line coverage, not gated | 99.3% with branches, gated at 95% |
| Types | 46 mypy errors, no `py.typed` | 0 errors, `py.typed` shipped |
| Image | 1.0 GB, health check on `/health` | 857 MB, labelled, `/ready` check, compose stack with the dashboard |
| Delivery | tests and lint | matrix CI, pinned-runtime job, Docker smoke test, CodeQL, dependency audit, Dependabot, release workflow, pre-commit, Makefile |
| Dashboard | One 408 KB file; D3 and fonts from two CDNs; Lighthouse 93 / 97 / 96 / 90 (mobile); live mode pointed at one hard-coded host; the API's weather status was inserted as raw HTML (a stand-in hostile API made it run script) | 91 KB page, self-hosted D3 and fonts, no third-party requests; Lighthouse 99 / 100 / 100 / 100; keyboard navigation and ARIA labelling (axe-core: 0 violations), dark theme, shareable links, CSV export, live API configurable, API-supplied text escaped |
| Project files | README, model card, operations notes | plus [CHANGELOG](CHANGELOG.md), [CONTRIBUTING](CONTRIBUTING.md), [SECURITY](SECURITY.md), [CITATION](CITATION.cff), issue and PR templates, `.env.example` |

The full list is in the [changelog](CHANGELOG.md).

## Repository layout

```
src/dosentinel/    library: ingest, validate, features, models, calibration, decision, faults, serving, api, bundles, observability
scripts/           runnable pipelines and experiments (see scripts/README.md), smoke_test.py, bench_api.py
tests/             336 tests: leakage tests for every forecaster and feature set, API contract, bundle integrity, observability, dashboard build
dashboard/         template, precomputed replay data and US map for the dashboard
docs/              built dashboard and case study (served by GitHub Pages)
config/            sites.yaml: the 14 sites, their selection rationale and exclusions
data/              site-selection tables, coordinates and the data manifest (see data/README.md)
results/           result tables written by the scripts (see results/README.md)
reports/           RESULTS.md (all experiments) and EDA.md with figures
models/            trained per-site bundles used by the API, and MANIFEST.json
Makefile  Dockerfile  docker-compose.yml  render.yaml  .env.example  requirements-serve.txt  requirements-lock.txt
PROBLEM.md  MODEL_CARD.md  OPERATIONS.md  CHANGELOG.md  CONTRIBUTING.md  SECURITY.md  CITATION.cff
```

## Develop

```bash
pip install -e ".[dev,serve]"      # Python 3.11 or newer
make check                         # lint + types + tests with the coverage gate + model manifest
make serve                         # API with auto-reload on :8000
make dashboard                     # rebuild docs/index.html from dashboard/
```

`make help` lists every target. [CONTRIBUTING.md](CONTRIBUTING.md) covers the workflow; the optional `pre-commit` hooks run the cheap checks before each commit.

<details>
<summary>Regenerate the data and models from scratch (hours, mostly waiting on USGS rate limits)</summary>

```bash
export USGS_API_KEY=...                    # free key: https://api.waterdata.usgs.gov/signup
python scripts/pull_data.py --years 5      # raw USGS data for the sites in config/sites.yaml
python scripts/validate_sites.py           # quality flags -> data/clean
python scripts/train_models.py             # per-site bundles -> models/ (adds weather models and blend margins when
                                           #   data/weather and data/chronos2_cache exist)
python scripts/pull_weather.py             # optional: weather for the weather experiments
python scripts/make_manifest.py --check    # verify processed data against data/MANIFEST.json
make manifest                              # rewrite models/MANIFEST.json (use the pinned environment)
```

Experiment scripts and what each produces are indexed in [scripts/README.md](scripts/README.md). The pretrained-model experiments need the `foundation` extra (`pip install -e ".[foundation]"`) and were run in a separate virtual environment.

</details>

## Configuration

Every setting is an environment variable and every one is optional; [.env.example](.env.example) has them all with their defaults.

| Variable | Effect |
|---|---|
| `USGS_API_KEY` | Raises the USGS rate limit (needed on shared hosts) |
| `DOSENTINEL_WEATHER` | `off` serves the weather-free model (what the deployment and the monitored holdout use) |
| `DOSENTINEL_API_KEYS`, `DOSENTINEL_RATE_LIMIT`, `DOSENTINEL_CORS` | Optional access control, per-client rate limit, allowed browser origins |
| `DOSENTINEL_VERIFY_MODELS` | `off` skips the bundle hash check (experiments only) |
| `DOSENTINEL_LOG`, `DOSENTINEL_LOG_FORMAT` | Log served forecasts to a JSON-lines file (turns on `/monitor`); `json` or `text` logs |

Deployment (the Render blueprint, access control, the retrain rule) is in [OPERATIONS.md](OPERATIONS.md).

## Limitations

- **One evaluation period.** The final year was reused across experiments; only the forward holdout is untouched, and it has not accumulated yet. Four pre-registered held-out sites (frozen pipeline, nothing tuned) confirm the forecasts and interval coverage but give no clear answer on alerts (three or fewer sites, 3 to 75 episodes each); see [results section 16](reports/RESULTS.md#16-held-out-sites-the-frozen-pipeline-on-sites-that-played-no-part-in-any-decision).
- **Faults are synthetic.** No real labelled sensor faults exist in the data, and the injected shapes are simple.
- **Selection.** Sites were filtered on last-year data quality, which may favour well-instrumented ones; low-oxygen episodes are rare at some sites (as few as 7 in two years).
- **Provisional data is revised** by USGS after the fact, and the model forecasts from what is available now.
- **Weather results use reanalysis** as a stand-in for observed rainfall, and the 24 h weather gain is mildly optimistic.
- **Fourteen sites.** Without re-validation the models do not transfer to other sites.
- **Not a compliance tool.** It supports a human decision; see [MODEL_CARD.md](MODEL_CARD.md).

## Next steps

Each follows from a limitation above: read the first full forward-holdout evaluation once the scheduled job has accumulated enough forecasts; replace pickled bundles with a non-executable format and sign them; publish the image to a registry from the release workflow; bring live weather back with a keyed provider; collect real labelled sensor faults.

## Reproducibility

Exact package versions are in [requirements-lock.txt](requirements-lock.txt) (research environment) and [requirements-serve.txt](requirements-serve.txt) (the production pins the image installs); `data/MANIFEST.json` holds SHA-256 hashes, sizes, row counts and time ranges of every processed data file and `models/MANIFEST.json` those of every model bundle; seeds are fixed in the models and set in the scripts.

## Origins and credits

DO Sentinel was created by [Mounusha25](https://github.com/Mounusha25) ([original repository](https://github.com/Mounusha25/DO_sentinel), MIT). This repository is an extended edition: it keeps the original science and evaluation and adds the engineering listed under [What's new in this edition](#whats-new-in-this-edition). The data are public USGS and Open-Meteo data, and the optional pretrained model is Chronos-2.

## License

MIT, see [LICENSE](LICENSE); the copyright notice of the original project is kept, as the licence requires. Check the USGS and Open-Meteo terms before redistributing derived data at scale. To cite this work, see [CITATION.cff](CITATION.cff).
