# NightWatch UZ: final evaluation

Predictions made once from the `protocol-frozen` commit 9df1d23b71ca. This report was made from the stored predictions at commit 9df1d23b71ca, 03 Dec 2026 05:21 UTC.

> This is a retrospective chronological hold-out evaluation. The final model was selected after collection ended, and its test predictions were made afterwards from the stored 18:00 snapshots. These predictions were not issued on the original evenings.

Training nights: 14 (140 location-nights). Test nights: 5 (50 location-nights): 2026-11-28, 2026-11-29, 2026-11-30, 2026-12-01, 2026-12-02.

Selected model: **M1 (alpha=10.0)** (cross-validation MAE: M1 1.535, M2 1.731 °C; used only for choosing).

## Accuracy on the test nights

| method | MAE °C | RMSE °C | bias °C | R² |
|---|---|---|---|---|
| P0 | 5.162 | 5.468 | +5.162 | -2.200 |
| P1 | 1.365 | 1.661 | -0.883 | 0.705 |
| M1 (selected) | 1.036 | 1.286 | -0.193 | 0.823 |
| M2 | 1.243 | 1.706 | +0.196 | 0.688 |
| provider forecast (Q3 only) | 0.340 | 0.447 | +0.084 | 0.979 |

**O3** (target: at least 15% lower MAE than P0): reduction 79.9%; target met. 95% interval of mean d: -4.900 to -3.569 °C.

### Q1: selected model against persistence P0 (main comparison)

H0: E[d_t] = 0 (equal expected absolute error). H1: E[d_t] ≠ 0. Two-sided, α = 0.05. d_t = mean over the night's points of |model error| − |P0 error|; below 0 means the model was better.

| night | d_t (°C) |
|---|---|
| 2026-11-28 | -5.012 |
| 2026-11-29 | -4.826 |
| 2026-11-30 | -3.735 |
| 2026-12-01 | -3.527 |
| 2026-12-02 | -3.530 |

- Mean d = -4.126 °C over n = 5 test nights (4 pairs of nights exactly one day apart).
- DM* (HLN) = -10.515, t with 4 df, p < 0.001.
- 95% block-bootstrap interval of mean d: -4.900 to -3.569 °C (4 usable 2-night blocks).
- Autocorrelation of d_t: lag 1 0.44, lag 2 -0.25.
- Second check with squared error: mean d = -28.244 °C², p = 0.001.

*With this few test nights the comparison is exploratory only: the HLN correction and the bootstrap do not make it a precise evaluation, and autocorrelation estimates from so few nights cannot show independence (protocol C2).*

### Q2: dew-point gap at 18:00 and the overnight drop (training nights, exploratory)

Pearson r = 0.514, p < 0.001, n = 140 location-nights. The ten points of one night share its weather, so the location-nights are not independent; the p-value is a rough guide only. Correlation, not cause.

### Q3: selected model against the provider forecast (exploratory)

H0: E[d_t] = 0 (equal expected absolute error). H1: E[d_t] ≠ 0. Two-sided, α = 0.05. d_t = mean over the night's points of |model error| − |provider error|; below 0 means the model was better.

| night | d_t (°C) |
|---|---|
| 2026-11-28 | +0.158 |
| 2026-11-29 | +0.974 |
| 2026-11-30 | +0.855 |
| 2026-12-01 | +1.133 |
| 2026-12-02 | +0.360 |

- Mean d = 0.696 °C over n = 5 test nights (4 pairs of nights exactly one day apart).
- DM* (HLN) = 4.345, t with 4 df, p = 0.012.
- 95% block-bootstrap interval of mean d: +0.557 to +0.990 °C (4 usable 2-night blocks).
- Autocorrelation of d_t: lag 1 -0.26, lag 2 -0.03.
- Second check with squared error: mean d = 1.453 °C², p = 0.017.

*With this few test nights the comparison is exploratory only: the HLN correction and the bootstrap do not make it a precise evaluation, and autocorrelation estimates from so few nights cannot show independence (protocol C2).*

### Q4 / O4: cold-night alert, selected model (night minimum ≤ 5 °C)

TP 17, FP 7, FN 3, TN 23; precision 0.71, recall 0.85, F1 0.77. Cold location-nights 20, cold calendar nights 5. Recall target 0.80 met.

### Q4 / O4: cold-night alert, P0 (night minimum ≤ 5 °C)

TP 3, FP 0, FN 17, TN 30; precision 1.00, recall 0.15, F1 0.26. Cold location-nights 20, cold calendar nights 5. Recall target 0.80 not met.

## Robustness (sensitivity only; changes nothing above)

- Back-filled values 0, back-fill runs 0.
- Leave one point out: model MAE from 1.004 to 1.051 °C.
- Without the three daytime features: MAE change -0.003 °C.
- Worst nights: 2026-12-01 (MAE 1.48), 2026-11-29 (MAE 1.30), 2026-11-30 (MAE 1.12)

## Residual checks (rough guide only)

- Normality (Shapiro-Wilk): W = 0.991, p = 0.968
- Equal variance (Breusch-Pagan, Koenker): LM = 1.03, p = 0.311
- Independence (night-mean residual): lag 1 -0.28 (4 pairs), lag 2 -0.17 (3 pairs)
- Limit: points of one night share its weather, so residuals are not independent; p-values are a rough guide on few nights.

