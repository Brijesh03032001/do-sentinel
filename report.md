# Monitoring report, 2026-12-18T22:05:11+00:00

* Sites checked: 14 (failed: none)
* Retrain recommended: USGS-03290500
* Input drift alerts (two or more inputs far outside their normal year-to-year range): none
* Matured forecasts scored so far (forward holdout): 236

## Forward holdout

| Forecaster | Horizon | n | MAE (mg/L) | 80% coverage |
|---|---|---|---|---|
| gbm | 1 h | 56 | 0.073 | 0.84 |
| gbm | 3 h | 56 | 0.104 | 0.86 |
| gbm | 6 h | 56 | 0.146 | 0.82 |
| gbm | 12 h | 42 | 0.188 | 0.86 |
| gbm | 24 h | 26 | 0.282 | 0.85 |

## Sites

| Site | Model | Weather | Action | Input drift | Output drift | Retrain |
|---|---|---|---|---|---|---|
| USGS-01184000 | gbm | disabled | none | elevated | unknown | no |
| USGS-01654500 | gbm | disabled | none | elevated | unknown | no |
| USGS-02110400 | gbm | disabled | none | major (1 major) | unknown | no |
| USGS-02110704 | gbm | disabled | none | major (1 major) | unknown | no |
| USGS-02336313 | gbm | disabled | maintenance | moderate | unknown | no |
| USGS-02344630 | gbm | disabled | none | elevated | unknown | no |
| USGS-03290500 | gbm | disabled | none | elevated | unknown | yes: 35% of DO missing over the last 7 days |
| USGS-03293500 | gbm | disabled | none | major (1 major) | unknown | no |
| USGS-05576195 | gbm | disabled | warning | major (1 major) | unknown | no |
| USGS-07143672 | gbm | disabled | none | elevated | unknown | no |
| USGS-08065350 | gbm | disabled | none | major (1 major) | unknown | no |
| USGS-08068000 | gbm | disabled | none | stable | unknown | no |
| USGS-08211200 | gbm | disabled | none | major (1 major) | unknown | no |
| USGS-10133650 | gbm | disabled | none | elevated | unknown | no |
