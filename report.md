# Monitoring report, 2026-12-31T06:33:54+00:00

* Sites checked: 14 (failed: none)
* Retrain recommended: USGS-07143672
* Input drift alerts (two or more inputs far outside their normal year-to-year range): none
* Matured forecasts scored so far (forward holdout): 2425

## Forward holdout

| Forecaster | Horizon | n | MAE (mg/L) | 80% coverage |
|---|---|---|---|---|
| gbm | 1 h | 494 | 0.071 | 0.87 |
| gbm | 3 h | 494 | 0.119 | 0.86 |
| gbm | 6 h | 493 | 0.193 | 0.85 |
| gbm | 12 h | 478 | 0.260 | 0.83 |
| gbm | 24 h | 466 | 0.354 | 0.83 |

## Sites

| Site | Model | Weather | Action | Input drift | Output drift | Retrain |
|---|---|---|---|---|---|---|
| USGS-01184000 | gbm | disabled | maintenance | elevated | unknown | no |
| USGS-01654500 | gbm | disabled | none | elevated | unknown | no |
| USGS-02110400 | gbm | disabled | none | major (1 major) | unknown | no |
| USGS-02110704 | gbm | disabled | none | stable | unknown | no |
| USGS-02336313 | gbm | disabled | none | moderate | unknown | no |
| USGS-02344630 | gbm | disabled | none | stable | unknown | no |
| USGS-03290500 | gbm | disabled | none | stable | unknown | no |
| USGS-03293500 | gbm | disabled | none | major (1 major) | unknown | no |
| USGS-05576195 | gbm | disabled | warning | major (1 major) | unknown | no |
| USGS-07143672 | gbm | disabled | none | moderate | unknown | yes: 80% of DO missing over the last 7 days |
| USGS-08065350 | gbm | disabled | none | elevated | unknown | no |
| USGS-08068000 | gbm | disabled | none | stable | unknown | no |
| USGS-08211200 | gbm | disabled | none | major (1 major) | unknown | no |
| USGS-10133650 | gbm | disabled | none | elevated | unknown | no |
