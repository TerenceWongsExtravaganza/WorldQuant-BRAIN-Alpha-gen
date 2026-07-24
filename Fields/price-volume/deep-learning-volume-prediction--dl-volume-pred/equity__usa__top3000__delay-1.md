---
dataset_id: "dl_volume_pred"
dataset_name: "Deep Learning Volume Prediction"
category: "Price Volume"
instrument_type: "EQUITY"
region: "USA"
universe: "TOP3000"
delay: 1
field_count: 8
generated_at: "2026-07-24T14:56:37+08:00"
---

# Deep Learning Volume Prediction (`dl_volume_pred`) data fields

**Category:** Price Volume

This dataset leverages deep learning techniques to predict future trading volume for stocks by analyzing time series chart images, mimicking the decision-making process of retail traders. It utilizes pre-trained convolutional neural networks (CNNs) to extract features from visual representations of financial data, such as OHLC charts and barcharts, and combines multiple uncorrelated prediction modules (including news count, price-volume averages, and direct volume data) to generate robust volume forecasts. The dataset covers all stocks and incorporates fallback logic using 20-day average volumes to ensure reliability. By providing forward-looking volume estimates, this resource can help identify periods of heightened market activity, anticipate liquidity changes, and improve the timing and risk management of price movement predictions.

## Availability represented by this file

- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`

Every field below was returned by BRAIN for this exact configuration. A field should not be assumed available in other regions, universes, instrument types, or delays unless a corresponding cached file confirms it.

## Dataset metrics

- Fields reported by dataset: 8
- Users: 20
- Alphas generated: 32
- Coverage: 1 (100.00%)
- Value score: 4

## LLM usage guidance

- Use the exact field ID shown in code formatting when generating FASTEXPR.
- Check `Field type` before choosing operators. VECTOR fields normally require a `vec_*` aggregation before scalar time-series or cross-sectional operations.
- Treat adoption and value metrics as research context, not proof of alpha quality.
- Do not use a field outside the configuration documented above without checking another BRAIN response.

## Fields

### `predicted_daily_volume_from_news_image`

Estimated daily trading volume based on news count chart image analysis.

- Field type: `MATRIX`
- Dataset: `dl_volume_pred` (Deep Learning Volume Prediction)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 7
- Alphas generated: 7
- Coverage: 1 (100.00%)
- Value score: Not reported

### `predicted_daily_volume_from_ohlcv_image`

As-of T-1 predicted next-day trading volume normalized as specified by the USA_IMG_pred_OHLCV_D1 module, using only OHLCV inputs without event or news overlays, typically normalized to volume relative to ADV20

- Field type: `MATRIX`
- Dataset: `dl_volume_pred` (Deep Learning Volume Prediction)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 12
- Alphas generated: 16
- Coverage: 1 (100.00%)
- Value score: Not reported

### `predicted_daily_volume_from_pva20_image`

Estimated daily trading volume derived from price-volume average 20-day chart image.

- Field type: `MATRIX`
- Dataset: `dl_volume_pred` (Deep Learning Volume Prediction)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 4
- Alphas generated: 4
- Coverage: 1 (100.00%)
- Value score: Not reported

### `predicted_daily_volume_from_volume_image`

Estimated daily trading volume based on direct volume chart image analysis.

- Field type: `MATRIX`
- Dataset: `dl_volume_pred` (Deep Learning Volume Prediction)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 5
- Alphas generated: 5
- Coverage: 1 (100.00%)
- Value score: Not reported

### `volume_ratio_prediction_from_news_image`

Predicted ratio of future to current volume using news count chart image analysis.

- Field type: `MATRIX`
- Dataset: `dl_volume_pred` (Deep Learning Volume Prediction)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 1 (100.00%)
- Value score: Not reported

### `volume_ratio_prediction_from_ohlcv_image`

As-of T–1 predicted next-day trading volume normalized (usually volume/ADV20), using only OHLCV inputs without event or news overlays

- Field type: `MATRIX`
- Dataset: `dl_volume_pred` (Deep Learning Volume Prediction)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 1 (100.00%)
- Value score: Not reported

### `volume_ratio_prediction_from_pva20_image`

Predicted ratio of future to current volume using price-volume average 20-day chart image.

- Field type: `MATRIX`
- Dataset: `dl_volume_pred` (Deep Learning Volume Prediction)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 1 (100.00%)
- Value score: Not reported

### `volume_ratio_prediction_from_volume_image`

Predicted ratio of future to current volume using direct volume chart image analysis.

- Field type: `MATRIX`
- Dataset: `dl_volume_pred` (Deep Learning Volume Prediction)
- Category: Price Volume
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 1 (100.00%)
- Value score: Not reported

## Cache notes

- This file is an account-specific snapshot of the BRAIN API.
- Run the helper with `--force` to refresh changing descriptions and metrics.
