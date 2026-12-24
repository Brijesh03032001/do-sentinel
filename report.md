# Monitoring report, 2026-12-24T06:14:46+00:00

* Sites checked: 13 (failed: USGS-08211200)
* Retrain recommended: none
* Input drift alerts (two or more inputs far outside their normal year-to-year range): none
* Matured forecasts scored so far (forward holdout): 1244

## Forward holdout

| Forecaster | Horizon | n | MAE (mg/L) | 80% coverage |
|---|---|---|---|---|
| gbm | 1 h | 258 | 0.074 | 0.84 |
| gbm | 3 h | 258 | 0.106 | 0.88 |
| gbm | 6 h | 257 | 0.181 | 0.86 |
| gbm | 12 h | 243 | 0.236 | 0.85 |
| gbm | 24 h | 228 | 0.304 | 0.87 |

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
| USGS-03293500 | gbm | disabled | none | major (1 major) | unknown | no |
| USGS-05576195 | gbm | disabled | warning | major (1 major) | unknown | no |
| USGS-07143672 | gbm | disabled | none | elevated | unknown | no |
| USGS-08065350 | gbm | disabled | none | major (1 major) | unknown | no |
| USGS-08068000 | gbm | disabled | none | stable | unknown | no |
| USGS-08211200 | - | - | - | - | - | error: UpstreamError: USGS API still failing after 2 attempts (HTTP 429, Retry-After 954s): https://api.waterdata.usgs.gov/ogcapi/v0/collections/continuous/items |
| USGS-10133650 | gbm | disabled | none | elevated | unknown | no |
