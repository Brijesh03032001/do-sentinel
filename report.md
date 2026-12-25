# Monitoring report, 2026-12-25T06:12:32+00:00

* Sites checked: 14 (failed: none)
* Retrain recommended: none
* Input drift alerts (two or more inputs far outside their normal year-to-year range): USGS-03293500
* Matured forecasts scored so far (forward holdout): 1439

## Forward holdout

| Forecaster | Horizon | n | MAE (mg/L) | 80% coverage |
|---|---|---|---|---|
| gbm | 1 h | 297 | 0.075 | 0.85 |
| gbm | 3 h | 297 | 0.121 | 0.86 |
| gbm | 6 h | 296 | 0.209 | 0.82 |
| gbm | 12 h | 282 | 0.273 | 0.82 |
| gbm | 24 h | 267 | 0.379 | 0.82 |

## Sites

| Site | Model | Weather | Action | Input drift | Output drift | Retrain |
|---|---|---|---|---|---|---|
| USGS-01184000 | gbm | disabled | none | elevated | unknown | no |
| USGS-01654500 | gbm | disabled | none | elevated | unknown | no |
| USGS-02110400 | gbm | disabled | none | major (1 major) | unknown | no |
| USGS-02110704 | gbm | disabled | none | stable | unknown | no |
| USGS-02336313 | gbm | disabled | none | moderate | unknown | no |
| USGS-02344630 | gbm | disabled | none | stable | unknown | no |
| USGS-03290500 | gbm | disabled | none | elevated | unknown | no |
| USGS-03293500 | gbm | disabled | none | major (2 major) | unknown | no |
| USGS-05576195 | gbm | disabled | none | major (1 major) | unknown | no |
| USGS-07143672 | gbm | disabled | none | elevated | unknown | no |
| USGS-08065350 | gbm | disabled | none | major (1 major) | unknown | no |
| USGS-08068000 | gbm | disabled | none | stable | unknown | no |
| USGS-08211200 | gbm | disabled | none | major (1 major) | unknown | no |
| USGS-10133650 | gbm | disabled | none | elevated | unknown | no |
