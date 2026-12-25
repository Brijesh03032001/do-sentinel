# Monitoring report, 2026-12-25T13:56:29+00:00

* Sites checked: 14 (failed: none)
* Retrain recommended: none
* Input drift alerts (two or more inputs far outside their normal year-to-year range): USGS-03293500
* Matured forecasts scored so far (forward holdout): 1502

## Forward holdout

| Forecaster | Horizon | n | MAE (mg/L) | 80% coverage |
|---|---|---|---|---|
| gbm | 1 h | 310 | 0.075 | 0.85 |
| gbm | 3 h | 310 | 0.122 | 0.85 |
| gbm | 6 h | 309 | 0.207 | 0.83 |
| gbm | 12 h | 295 | 0.283 | 0.81 |
| gbm | 24 h | 278 | 0.384 | 0.81 |

## Sites

| Site | Model | Weather | Action | Input drift | Output drift | Retrain |
|---|---|---|---|---|---|---|
| USGS-01184000 | gbm | disabled | none | elevated | unknown | no |
| USGS-01654500 | gbm | disabled | none | elevated | unknown | no |
| USGS-02110400 | gbm | disabled | none | major (1 major) | unknown | no |
| USGS-02110704 | gbm | disabled | maintenance | stable | unknown | no |
| USGS-02336313 | gbm | disabled | none | moderate | unknown | no |
| USGS-02344630 | gbm | disabled | none | stable | unknown | no |
| USGS-03290500 | gbm | disabled | none | moderate | unknown | no |
| USGS-03293500 | gbm | disabled | none | major (2 major) | unknown | no |
| USGS-05576195 | gbm | disabled | none | major (1 major) | unknown | no |
| USGS-07143672 | gbm | disabled | none | elevated | unknown | no |
| USGS-08065350 | gbm | disabled | none | major (1 major) | unknown | no |
| USGS-08068000 | gbm | disabled | none | stable | unknown | no |
| USGS-08211200 | gbm | disabled | none | major (1 major) | unknown | no |
| USGS-10133650 | gbm | disabled | none | elevated | unknown | no |
