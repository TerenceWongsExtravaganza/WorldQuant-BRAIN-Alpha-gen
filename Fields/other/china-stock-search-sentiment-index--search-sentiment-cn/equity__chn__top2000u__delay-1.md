---
dataset_id: "search_sentiment_cn"
dataset_name: "China Stock Search Sentiment Index"
category: "Other"
instrument_type: "EQUITY"
region: "CHN"
universe: "TOP2000U"
delay: 1
field_count: 3
generated_at: "2026-12-25T12:20:55+08:00"
---

# China Stock Search Sentiment Index (`search_sentiment_cn`) data fields

**Category:** Other

This dataset provides daily search volume analytics for CSI500 and CSI300 stocks, using search engine data as a proxy for investor interest in the Chinese equity market. By tracking the frequency and intensity of stock-related keyword searches, the dataset captures shifts in public attention and sentiment toward individual companies and sectors. Such search-based sentiment indicators can serve as leading signals for price movements, as spikes in search activity often precede changes in trading volume, volatility, and market direction. The dataset is particularly valuable for short-term forecasting, event-driven strategies, and understanding behavioral trends among retail and institutional investors in China.

## Availability represented by this file

- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`

Every field below was returned by BRAIN for this exact configuration. A field should not be assumed available in other regions, universes, instrument types, or delays unless a corresponding cached file confirms it.

## Dataset metrics

- Fields reported by dataset: 3
- Users: 67
- Alphas generated: 122
- Coverage: 0.9994 (99.94%)
- Value score: 4

## LLM usage guidance

- Use the exact field ID shown in code formatting when generating FASTEXPR.
- Check `Field type` before choosing operators. VECTOR fields normally require a `vec_*` aggregation before scalar time-series or cross-sectional operations.
- Treat adoption and value metrics as research context, not proof of alpha quality.
- Do not use a field outside the configuration documented above without checking another BRAIN response.

## Fields

### `aggregate_search_interest_score`

Baidu Search Index for the stock across all devices (PC and mobile) for the given date; proxy for investor interest; -1 indicates missing/unknown value

- Field type: `VECTOR`
- Dataset: `search_sentiment_cn` (China Stock Search Sentiment Index)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 134
- Alphas generated: 283
- Coverage: 0.9994 (99.94%)
- Value score: Not reported
- Underutilized: yes

### `desktop_search_activity_metric`

Baidu Search Index for the stock from PC/desktop searches for the given date; proxy for investor attention

- Field type: `VECTOR`
- Dataset: `search_sentiment_cn` (China Stock Search Sentiment Index)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 58
- Alphas generated: 82
- Coverage: 0.9994 (99.94%)
- Value score: Not reported
- Underutilized: yes

### `mobile_search_engagement_score`

Baidu Search Index for the stock from mobile device searches for the given date; proxy for investor attention

- Field type: `VECTOR`
- Dataset: `search_sentiment_cn` (China Stock Search Sentiment Index)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 61
- Alphas generated: 89
- Coverage: 0.9994 (99.94%)
- Value score: Not reported
- Underutilized: yes

## Cache notes

- This file is an account-specific snapshot of the BRAIN API.
- Run the helper with `--force` to refresh changing descriptions and metrics.
