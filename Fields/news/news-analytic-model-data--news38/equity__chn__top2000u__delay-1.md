---
dataset_id: "news38"
dataset_name: "News Analytic Model Data"
category: "News"
instrument_type: "EQUITY"
region: "CHN"
universe: "TOP2000U"
delay: 1
field_count: 63
generated_at: "2026-12-25T12:23:38+08:00"
---

# News Analytic Model Data (`news38`) data fields

**Category:** News

This dataset delivers real-time and historical financial news, blogs, and sentiment analytics sourced from thousands of global websites and media outlets. It includes structured metadata such as headlines, story content, assigned and derived tickers/topics, market-moving potential indicators, sentiment scores, readership metrics, and corporate event details. Advanced natural language processing and machine learning models generate analytics like market-moving news probability, sentiment, and novelty scores for each story. By quantifying news impact and sentiment, this dataset enables users to identify market-moving events, gauge investor sentiment, and detect abnormal price movement risks, making it highly valuable for predicting short-term price reactions and supporting event-driven trading strategies.

## Availability represented by this file

- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`

Every field below was returned by BRAIN for this exact configuration. A field should not be assumed available in other regions, universes, instrument types, or delays unless a corresponding cached file confirms it.

## Dataset metrics

- Fields reported by dataset: 63
- Users: 9
- Alphas generated: 11
- Coverage: 0.9275 (92.75%)
- Value score: 6

## LLM usage guidance

- Use the exact field ID shown in code formatting when generating FASTEXPR.
- Check `Field type` before choosing operators. VECTOR fields normally require a `vec_*` aggregation before scalar time-series or cross-sectional operations.
- Treat adoption and value metrics as research context, not proof of alpha quality.
- Do not use a field outside the configuration documented above without checking another BRAIN response.

## Fields

### `longform_market_impact_indicator`

Market-moving potential indicator for longform news stories.

- Field type: `VECTOR`
- Dataset: `news38` (News Analytic Model Data)
- Category: News
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 3
- Alphas generated: 0
- Coverage: 0.9382 (93.82%)
- Value score: Not reported
- Underutilized: yes

### `market_impact_indicator`

Indicator of the news story's potential to move markets.

- Field type: `VECTOR`
- Dataset: `news38` (News Analytic Model Data)
- Category: News
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 4
- Alphas generated: 0
- Coverage: 0.9382 (93.82%)
- Value score: Not reported
- Underutilized: yes

### `mws38_action`

News action

- Field type: `VECTOR`
- Dataset: `news38` (News Analytic Model Data)
- Category: News
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9382 (93.82%)
- Value score: Not reported
- Underutilized: yes

### `mws38_analytics_entitlement`

News entitlement ID (EID)

- Field type: `VECTOR`
- Dataset: `news38` (News Analytic Model Data)
- Category: News
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.933 (93.30%)
- Value score: Not reported
- Underutilized: yes

### `mws38_analytics_time`

News time

- Field type: `VECTOR`
- Dataset: `news38` (News Analytic Model Data)
- Category: News
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.933 (93.30%)
- Value score: Not reported
- Underutilized: yes

### `mws38_entitlement`

News entitlement ID (EID)

- Field type: `VECTOR`
- Dataset: `news38` (News Analytic Model Data)
- Category: News
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9382 (93.82%)
- Value score: Not reported
- Underutilized: yes

### `mws38_headlinetones_entitlement`

News entitlement ID (EID)

- Field type: `VECTOR`
- Dataset: `news38` (News Analytic Model Data)
- Category: News
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 0
- Coverage: 0.938 (93.80%)
- Value score: Not reported
- Underutilized: yes

### `mws38_headlinetones_tc_entitlement`

News entitlement ID (EID)

- Field type: `VECTOR`
- Dataset: `news38` (News Analytic Model Data)
- Category: News
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9382 (93.82%)
- Value score: Not reported
- Underutilized: yes

### `mws38_headlinetones_tc_time`

News time

- Field type: `VECTOR`
- Dataset: `news38` (News Analytic Model Data)
- Category: News
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9382 (93.82%)
- Value score: Not reported
- Underutilized: yes

### `mws38_headlinetones_time`

News time

- Field type: `VECTOR`
- Dataset: `news38` (News Analytic Model Data)
- Category: News
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.938 (93.80%)
- Value score: Not reported
- Underutilized: yes

### `mws38_negative_freq`

Negative frequency

- Field type: `VECTOR`
- Dataset: `news38` (News Analytic Model Data)
- Category: News
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 3
- Alphas generated: 0
- Coverage: 0.938 (93.80%)
- Value score: Not reported
- Underutilized: yes

### `mws38_negative_score`

Negative score

- Field type: `VECTOR`
- Dataset: `news38` (News Analytic Model Data)
- Category: News
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 3
- Alphas generated: 0
- Coverage: 0.938 (93.80%)
- Value score: Not reported
- Underutilized: yes

### `mws38_positive_freq`

Positive frequency

- Field type: `VECTOR`
- Dataset: `news38` (News Analytic Model Data)
- Category: News
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 5
- Alphas generated: 0
- Coverage: 0.938 (93.80%)
- Value score: Not reported
- Underutilized: yes

### `mws38_positive_score`

Positive score

- Field type: `VECTOR`
- Dataset: `news38` (News Analytic Model Data)
- Category: News
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 3
- Alphas generated: 0
- Coverage: 0.938 (93.80%)
- Value score: Not reported
- Underutilized: yes

### `mws38_previous`

Previous news

- Field type: `VECTOR`
- Dataset: `news38` (News Analytic Model Data)
- Category: News
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.933 (93.30%)
- Value score: Not reported
- Underutilized: yes

### `mws38_related_num`

Number of stocks related to or affected by the news

- Field type: `VECTOR`
- Dataset: `news38` (News Analytic Model Data)
- Category: News
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.9382 (93.82%)
- Value score: Not reported
- Underutilized: yes

### `mws38_relevances`

Degree of relevance the news is to the corresponding stock

- Field type: `VECTOR`
- Dataset: `news38` (News Analytic Model Data)
- Category: News
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.9382 (93.82%)
- Value score: Not reported
- Underutilized: yes

### `mws38_score`

News score

- Field type: `VECTOR`
- Dataset: `news38` (News Analytic Model Data)
- Category: News
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 21
- Alphas generated: 39
- Coverage: 0.933 (93.30%)
- Value score: Not reported
- Underutilized: yes

### `mws38_sg_entitlement`

News entitlement ID (EID)

- Field type: `VECTOR`
- Dataset: `news38` (News Analytic Model Data)
- Category: News
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9382 (93.82%)
- Value score: Not reported
- Underutilized: yes

### `mws38_sg_negative_freq`

Negative frequency

- Field type: `VECTOR`
- Dataset: `news38` (News Analytic Model Data)
- Category: News
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.9382 (93.82%)
- Value score: Not reported
- Underutilized: yes

### `mws38_sg_negative_score`

Negative score

- Field type: `VECTOR`
- Dataset: `news38` (News Analytic Model Data)
- Category: News
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.9382 (93.82%)
- Value score: Not reported
- Underutilized: yes

### `mws38_sg_positive_freq`

Positive frequency

- Field type: `VECTOR`
- Dataset: `news38` (News Analytic Model Data)
- Category: News
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.9382 (93.82%)
- Value score: Not reported
- Underutilized: yes

### `mws38_sg_positive_score`

Positive score

- Field type: `VECTOR`
- Dataset: `news38` (News Analytic Model Data)
- Category: News
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9382 (93.82%)
- Value score: Not reported
- Underutilized: yes

### `mws38_sg_time`

News time

- Field type: `VECTOR`
- Dataset: `news38` (News Analytic Model Data)
- Category: News
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9382 (93.82%)
- Value score: Not reported
- Underutilized: yes

### `mws38_sg_tone_score`

Tone score

- Field type: `VECTOR`
- Dataset: `news38` (News Analytic Model Data)
- Category: News
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 4
- Alphas generated: 0
- Coverage: 0.9382 (93.82%)
- Value score: Not reported
- Underutilized: yes

### `mws38_storyanalytics_entitlement`

News entitlement ID (EID)

- Field type: `VECTOR`
- Dataset: `news38` (News Analytic Model Data)
- Category: News
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8583 (85.83%)
- Value score: Not reported
- Underutilized: yes

### `mws38_storyanalytics_score`

News score

- Field type: `VECTOR`
- Dataset: `news38` (News Analytic Model Data)
- Category: News
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 7
- Alphas generated: 0
- Coverage: 0.8583 (85.83%)
- Value score: Not reported
- Underutilized: yes

### `mws38_storyanalytics_time`

News time

- Field type: `VECTOR`
- Dataset: `news38` (News Analytic Model Data)
- Category: News
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8583 (85.83%)
- Value score: Not reported
- Underutilized: yes

### `mws38_storyanalytics_type`

News type

- Field type: `VECTOR`
- Dataset: `news38` (News Analytic Model Data)
- Category: News
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.8583 (85.83%)
- Value score: Not reported
- Underutilized: yes

### `mws38_storyanalytics_value`

News value

- Field type: `VECTOR`
- Dataset: `news38` (News Analytic Model Data)
- Category: News
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.8583 (85.83%)
- Value score: Not reported
- Underutilized: yes

### `mws38_tc_negative_freq`

Negative frequency

- Field type: `VECTOR`
- Dataset: `news38` (News Analytic Model Data)
- Category: News
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9382 (93.82%)
- Value score: Not reported
- Underutilized: yes

### `mws38_tc_negative_score`

Negative score

- Field type: `VECTOR`
- Dataset: `news38` (News Analytic Model Data)
- Category: News
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9382 (93.82%)
- Value score: Not reported
- Underutilized: yes

### `mws38_tc_positive_freq`

Positive frequency

- Field type: `VECTOR`
- Dataset: `news38` (News Analytic Model Data)
- Category: News
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9382 (93.82%)
- Value score: Not reported
- Underutilized: yes

### `mws38_tc_positive_score`

Positive score

- Field type: `VECTOR`
- Dataset: `news38` (News Analytic Model Data)
- Category: News
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9382 (93.82%)
- Value score: Not reported
- Underutilized: yes

### `mws38_tc_tone_score`

Tone score

- Field type: `VECTOR`
- Dataset: `news38` (News Analytic Model Data)
- Category: News
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 4
- Alphas generated: 0
- Coverage: 0.9382 (93.82%)
- Value score: Not reported
- Underutilized: yes

### `mws38_time`

News time

- Field type: `VECTOR`
- Dataset: `news38` (News Analytic Model Data)
- Category: News
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9382 (93.82%)
- Value score: Not reported
- Underutilized: yes

### `mws38_tone_score`

Tone score

- Field type: `VECTOR`
- Dataset: `news38` (News Analytic Model Data)
- Category: News
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 5
- Alphas generated: 7
- Coverage: 0.938 (93.80%)
- Value score: Not reported
- Underutilized: yes

### `mws38_type`

News type

- Field type: `VECTOR`
- Dataset: `news38` (News Analytic Model Data)
- Category: News
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.933 (93.30%)
- Value score: Not reported
- Underutilized: yes

### `mws38_uniq_action`

News action

- Field type: `VECTOR`
- Dataset: `news38` (News Analytic Model Data)
- Category: News
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9379 (93.79%)
- Value score: Not reported
- Underutilized: yes

### `mws38_uniq_entitlement`

News entitlement ID (EID)

- Field type: `VECTOR`
- Dataset: `news38` (News Analytic Model Data)
- Category: News
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9379 (93.79%)
- Value score: Not reported
- Underutilized: yes

### `mws38_uniq_hotlevel`

News hotlevel (all 0)

- Field type: `VECTOR`
- Dataset: `news38` (News Analytic Model Data)
- Category: News
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9379 (93.79%)
- Value score: Not reported
- Underutilized: yes

### `mws38_uniq_long_action`

News action

- Field type: `VECTOR`
- Dataset: `news38` (News Analytic Model Data)
- Category: News
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9382 (93.82%)
- Value score: Not reported
- Underutilized: yes

### `mws38_uniq_long_entitlement`

News entitlement ID (EID)

- Field type: `VECTOR`
- Dataset: `news38` (News Analytic Model Data)
- Category: News
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9382 (93.82%)
- Value score: Not reported
- Underutilized: yes

### `mws38_uniq_long_related_num`

Number of stocks related to or affected by the news

- Field type: `VECTOR`
- Dataset: `news38` (News Analytic Model Data)
- Category: News
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9382 (93.82%)
- Value score: Not reported
- Underutilized: yes

### `mws38_uniq_long_relevances`

Degree of relevance the news is to the corresponding stock

- Field type: `VECTOR`
- Dataset: `news38` (News Analytic Model Data)
- Category: News
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9382 (93.82%)
- Value score: Not reported
- Underutilized: yes

### `mws38_uniq_long_time`

News time

- Field type: `VECTOR`
- Dataset: `news38` (News Analytic Model Data)
- Category: News
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9382 (93.82%)
- Value score: Not reported
- Underutilized: yes

### `mws38_uniq_long_version`

News version

- Field type: `VECTOR`
- Dataset: `news38` (News Analytic Model Data)
- Category: News
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9382 (93.82%)
- Value score: Not reported
- Underutilized: yes

### `mws38_uniq_new_action`

News action

- Field type: `VECTOR`
- Dataset: `news38` (News Analytic Model Data)
- Category: News
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9382 (93.82%)
- Value score: Not reported
- Underutilized: yes

### `mws38_uniq_new_entitlement`

News entitlement ID (EID)

- Field type: `VECTOR`
- Dataset: `news38` (News Analytic Model Data)
- Category: News
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9382 (93.82%)
- Value score: Not reported
- Underutilized: yes

### `mws38_uniq_new_related_num`

Number of stocks related to or affected by the news

- Field type: `VECTOR`
- Dataset: `news38` (News Analytic Model Data)
- Category: News
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9382 (93.82%)
- Value score: Not reported
- Underutilized: yes

### `mws38_uniq_new_relevances`

Degree of relevance the news is to the corresponding stock

- Field type: `VECTOR`
- Dataset: `news38` (News Analytic Model Data)
- Category: News
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.9382 (93.82%)
- Value score: Not reported
- Underutilized: yes

### `mws38_uniq_new_time`

News time

- Field type: `VECTOR`
- Dataset: `news38` (News Analytic Model Data)
- Category: News
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9382 (93.82%)
- Value score: Not reported
- Underutilized: yes

### `mws38_uniq_new_version`

News version

- Field type: `VECTOR`
- Dataset: `news38` (News Analytic Model Data)
- Category: News
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9382 (93.82%)
- Value score: Not reported
- Underutilized: yes

### `mws38_uniq_related_num`

Number of stocks related to or affected by the news

- Field type: `VECTOR`
- Dataset: `news38` (News Analytic Model Data)
- Category: News
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9379 (93.79%)
- Value score: Not reported
- Underutilized: yes

### `mws38_uniq_relevances`

Degree of relevance the news is to the corresponding stock

- Field type: `VECTOR`
- Dataset: `news38` (News Analytic Model Data)
- Category: News
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 0
- Coverage: 0.9379 (93.79%)
- Value score: Not reported
- Underutilized: yes

### `mws38_uniq_time`

News time

- Field type: `VECTOR`
- Dataset: `news38` (News Analytic Model Data)
- Category: News
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9379 (93.79%)
- Value score: Not reported
- Underutilized: yes

### `mws38_uniq_version`

News version

- Field type: `VECTOR`
- Dataset: `news38` (News Analytic Model Data)
- Category: News
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9379 (93.79%)
- Value score: Not reported
- Underutilized: yes

### `mws38_value`

News value

- Field type: `VECTOR`
- Dataset: `news38` (News Analytic Model Data)
- Category: News
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 3
- Alphas generated: 0
- Coverage: 0.933 (93.30%)
- Value score: Not reported
- Underutilized: yes

### `mws38_version`

News version

- Field type: `VECTOR`
- Dataset: `news38` (News Analytic Model Data)
- Category: News
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9382 (93.82%)
- Value score: Not reported
- Underutilized: yes

### `new_market_impact_indicator`

Market-moving potential indicator for new unique news stories.

- Field type: `VECTOR`
- Dataset: `news38` (News Analytic Model Data)
- Category: News
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 2
- Coverage: 0.9382 (93.82%)
- Value score: Not reported
- Underutilized: yes

### `story_analytics_category`

Type or category of analytics value for the news story.

- Field type: `VECTOR`
- Dataset: `news38` (News Analytic Model Data)
- Category: News
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8583 (85.83%)
- Value score: Not reported
- Underutilized: yes

### `story_analytics_metric_value`

Numeric value of the analytics metric for the news story.

- Field type: `VECTOR`
- Dataset: `news38` (News Analytic Model Data)
- Category: News
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8583 (85.83%)
- Value score: Not reported
- Underutilized: yes

### `story_analytics_relevance_score`

Relevance or sentiment score assigned to the news story.

- Field type: `VECTOR`
- Dataset: `news38` (News Analytic Model Data)
- Category: News
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.8583 (85.83%)
- Value score: Not reported
- Underutilized: yes

## Cache notes

- This file is an account-specific snapshot of the BRAIN API.
- Run the helper with `--force` to refresh changing descriptions and metrics.
