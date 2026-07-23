---
dataset_id: "news18"
dataset_name: "Ravenpack News Data"
category: "News"
instrument_type: "EQUITY"
region: "USA"
universe: "TOP3000"
delay: 1
field_count: 121
generated_at: "2026-07-23T11:34:52+08:00"
---

# Ravenpack News Data (`news18`) data fields

**Category:** News

This dataset provides structured analytics derived from global news sources, focusing on sentiment, event detection, and entity relevance for financial markets. It includes granular sentiment scores for specific events and entities, measures of event novelty and relevance, and a comprehensive taxonomy for classifying news events. The data covers a wide range of entities such as companies, products, people, and macroeconomic factors, and is enriched with metadata like event timing, fact level, and source trustworthiness. By quantifying the tone and impact of news stories, this dataset enables investors and researchers to systematically monitor market sentiment, identify significant events, and generate predictive signals for price movements, making it a valuable tool for quantitative trading, risk management, and alpha generation.

## Availability represented by this file

- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`

Every field below was returned by BRAIN for this exact configuration. A field should not be assumed available in other regions, universes, instrument types, or delays unless a corresponding cached file confirms it.

## Dataset metrics

- Fields reported by dataset: 121
- Users: 8,262
- Alphas generated: 53,772
- Coverage: 0.7301 (73.01%)
- Value score: 1

## LLM usage guidance

- Use the exact field ID shown in code formatting when generating FASTEXPR.
- Check `Field type` before choosing operators. VECTOR fields normally require a `vec_*` aggregation before scalar time-series or cross-sectional operations.
- Treat adoption and value metrics as research context, not proof of alpha quality.
- Do not use a field outside the configuration documented above without checking another BRAIN response.

## Fields

### `composite_sentiment_score_2`

A combined sentiment score for a news story using multiple analysis techniques.

- Field type: `VECTOR`
- Dataset: `news18` (Ravenpack News Data)
- Category: News
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 41
- Alphas generated: 49
- Coverage: 1 (100.00%)
- Value score: Not reported

### `corporate_action_sentiment`

A sentiment score for news stories about corporate action announcements.

- Field type: `VECTOR`
- Dataset: `news18` (Ravenpack News Data)
- Category: News
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 35
- Alphas generated: 36
- Coverage: 1 (100.00%)
- Value score: Not reported

### `earnings_evaluation_sentiment`

A sentiment score for news stories about earnings evaluations.

- Field type: `VECTOR`
- Dataset: `news18` (Ravenpack News Data)
- Category: News
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 33
- Alphas generated: 52
- Coverage: 1 (100.00%)
- Value score: Not reported

### `editorial_commentary_sentiment_2`

A sentiment score for short commentary and editorials on equity markets.

- Field type: `VECTOR`
- Dataset: `news18` (Ravenpack News Data)
- Category: News
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 13
- Alphas generated: 20
- Coverage: 1 (100.00%)
- Value score: Not reported

### `entity_country_iso_code_4`

The two-letter ISO code representing the country associated with the entity.

- Field type: `VECTOR`
- Dataset: `news18` (Ravenpack News Data)
- Category: News
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 45
- Alphas generated: 47
- Coverage: 1 (100.00%)
- Value score: Not reported

### `equity_sentiment_score`

A sentiment score indicating the tone of news about global equities.

- Field type: `VECTOR`
- Dataset: `news18` (Ravenpack News Data)
- Category: News
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 24
- Alphas generated: 28
- Coverage: 1 (100.00%)
- Value score: Not reported

### `event_end_date_utc`

The UTC date when the event concludes.

- Field type: `VECTOR`
- Dataset: `news18` (Ravenpack News Data)
- Category: News
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 143
- Alphas generated: 185
- Coverage: 0.842 (84.20%)
- Value score: Not reported

### `event_end_date_utc_fast_d1`

The UTC date when the event concludes.

- Field type: `VECTOR`
- Dataset: `news18` (Ravenpack News Data)
- Category: News
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 208
- Alphas generated: 291
- Coverage: 0.9496 (94.96%)
- Value score: Not reported

### `event_end_time_utc`

The UTC timestamp when the event concludes.

- Field type: `VECTOR`
- Dataset: `news18` (Ravenpack News Data)
- Category: News
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 8
- Alphas generated: 9
- Coverage: 0.9507 (95.07%)
- Value score: Not reported

### `event_novelty_score_2`

A score indicating how new or unique a news event is within a 24-hour window.

- Field type: `VECTOR`
- Dataset: `news18` (Ravenpack News Data)
- Category: News
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 13
- Alphas generated: 14
- Coverage: 1 (100.00%)
- Value score: Not reported

### `event_sentiment_score`

A granular score representing the sentiment of a news event.

- Field type: `VECTOR`
- Dataset: `news18` (Ravenpack News Data)
- Category: News
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 35
- Alphas generated: 39
- Coverage: 1 (100.00%)
- Value score: Not reported

### `event_start_date_utc`

The UTC date when the event begins.

- Field type: `VECTOR`
- Dataset: `news18` (Ravenpack News Data)
- Category: News
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 172
- Alphas generated: 211
- Coverage: 0.9507 (95.07%)
- Value score: Not reported

### `event_start_time_utc`

The UTC timestamp when the event begins.

- Field type: `VECTOR`
- Dataset: `news18` (Ravenpack News Data)
- Category: News
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 5
- Alphas generated: 6
- Coverage: 0.842 (84.20%)
- Value score: Not reported

### `event_start_time_utc_fast_d1`

The UTC timestamp when the event begins.

- Field type: `VECTOR`
- Dataset: `news18` (Ravenpack News Data)
- Category: News
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 15
- Alphas generated: 20
- Coverage: 0.8403 (84.03%)
- Value score: Not reported

### `global_event_novelty_score_2`

A score indicating how novel an event is across all news providers within a 24-hour window.

- Field type: `VECTOR`
- Dataset: `news18` (Ravenpack News Data)
- Category: News
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 11
- Alphas generated: 12
- Coverage: 1 (100.00%)
- Value score: Not reported

### `global_novelty_chain_elapsed_ms`

Milliseconds elapsed between the first and current event in a global novelty chain.

- Field type: `VECTOR`
- Dataset: `news18` (Ravenpack News Data)
- Category: News
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 130
- Alphas generated: 137
- Coverage: 1 (100.00%)
- Value score: Not reported

### `mean_composite_sentiment_score`

The average composite sentiment score for news stories.

- Field type: `MATRIX`
- Dataset: `news18` (Ravenpack News Data)
- Category: News
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 95
- Alphas generated: 133
- Coverage: 1 (100.00%)
- Value score: Not reported

### `mean_corporate_action_sentiment`

The average sentiment score for news about corporate action announcements.

- Field type: `MATRIX`
- Dataset: `news18` (Ravenpack News Data)
- Category: News
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 36
- Alphas generated: 48
- Coverage: 1 (100.00%)
- Value score: Not reported

### `mean_earnings_evaluation_sentiment`

The average sentiment score for earnings evaluation news stories.

- Field type: `MATRIX`
- Dataset: `news18` (Ravenpack News Data)
- Category: News
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 59
- Alphas generated: 70
- Coverage: 1 (100.00%)
- Value score: Not reported

### `mean_editorial_commentary_sentiment`

The average sentiment score for editorials and commentary on equity markets.

- Field type: `MATRIX`
- Dataset: `news18` (Ravenpack News Data)
- Category: News
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 53
- Alphas generated: 62
- Coverage: 1 (100.00%)
- Value score: Not reported

### `mean_entity_relevance_score`

The average relevance score indicating how central an entity is to news stories.

- Field type: `MATRIX`
- Dataset: `news18` (Ravenpack News Data)
- Category: News
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 29
- Alphas generated: 44
- Coverage: 1 (100.00%)
- Value score: Not reported

### `mean_equity_sentiment_score`

The average sentiment score for news about global equities.

- Field type: `MATRIX`
- Dataset: `news18` (Ravenpack News Data)
- Category: News
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 77
- Alphas generated: 92
- Coverage: 1 (100.00%)
- Value score: Not reported

### `mean_event_novelty_score`

The average novelty score for events over a specified period.

- Field type: `MATRIX`
- Dataset: `news18` (Ravenpack News Data)
- Category: News
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 45
- Alphas generated: 52
- Coverage: 1 (100.00%)
- Value score: Not reported

### `mean_event_sentiment_score`

The average sentiment score for events over a specified period.

- Field type: `MATRIX`
- Dataset: `news18` (Ravenpack News Data)
- Category: News
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 37
- Alphas generated: 46
- Coverage: 1 (100.00%)
- Value score: Not reported

### `mean_merger_acquisition_sentiment`

The average sentiment score for news about mergers, acquisitions, and takeovers.

- Field type: `MATRIX`
- Dataset: `news18` (Ravenpack News Data)
- Category: News
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 112
- Alphas generated: 230
- Coverage: 1 (100.00%)
- Value score: Not reported

### `mean_news_impact_projection`

The average projected market impact score for news flashes.

- Field type: `MATRIX`
- Dataset: `news18` (Ravenpack News Data)
- Category: News
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 168
- Alphas generated: 251
- Coverage: 1 (100.00%)
- Value score: Not reported

### `merger_acquisition_sentiment`

A sentiment score for news stories about mergers, acquisitions, and takeovers.

- Field type: `VECTOR`
- Dataset: `news18` (Ravenpack News Data)
- Category: News
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 34
- Alphas generated: 39
- Coverage: 1 (100.00%)
- Value score: Not reported

### `news_impact_projection_score`

A score representing the projected market impact of a news flash.

- Field type: `VECTOR`
- Dataset: `news18` (Ravenpack News Data)
- Category: News
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 52
- Alphas generated: 57
- Coverage: 1 (100.00%)
- Value score: Not reported

### `novelty_chain_elapsed_ms`

Milliseconds elapsed between the first and current event in a novelty chain.

- Field type: `VECTOR`
- Dataset: `news18` (Ravenpack News Data)
- Category: News
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 114
- Alphas generated: 124
- Coverage: 1 (100.00%)
- Value score: Not reported

### `nws18_acb`

News sentiment specializing in corporate action announcements

- Field type: `VECTOR`
- Dataset: `news18` (Ravenpack News Data)
- Category: News
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 205
- Alphas generated: 564
- Coverage: 0.903 (90.30%)
- Value score: Not reported

### `nws18_bam`

Mergers and acquisitions sentiment indicator (e.g., -1 negative, 0 neutral, +1 positive)

- Field type: `VECTOR`
- Dataset: `news18` (Ravenpack News Data)
- Category: News
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 464
- Alphas generated: 1,148
- Coverage: 1 (100.00%)
- Value score: Not reported

### `nws18_bam_fast_d1`

Mergers and acquisitions sentiment indicator (e.g., -1 negative, 0 neutral, +1 positive)

- Field type: `VECTOR`
- Dataset: `news18` (Ravenpack News Data)
- Category: News
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 45
- Alphas generated: 55
- Coverage: 0.8633 (86.33%)
- Value score: Not reported

### `nws18_bee`

Earnings evaluation score indicating positive, neutral, or negative assessment (-1, 0, +1)

- Field type: `VECTOR`
- Dataset: `news18` (Ravenpack News Data)
- Category: News
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 274
- Alphas generated: 539
- Coverage: 1 (100.00%)
- Value score: Not reported

### `nws18_bee_fast_d1`

Earnings evaluation score indicating positive, neutral, or negative assessment (-1, 0, +1)

- Field type: `VECTOR`
- Dataset: `news18` (Ravenpack News Data)
- Category: News
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 12
- Alphas generated: 15
- Coverage: 1 (100.00%)
- Value score: Not reported

### `nws18_ber`

Earnings Release Indicator flag for earnings release events

- Field type: `VECTOR`
- Dataset: `news18` (Ravenpack News Data)
- Category: News
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 283
- Alphas generated: 637
- Coverage: 1 (100.00%)
- Value score: Not reported

### `nws18_ber_fast_d1`

Earnings Release Indicator flag for earnings release events

- Field type: `VECTOR`
- Dataset: `news18` (Ravenpack News Data)
- Category: News
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 2
- Alphas generated: 3
- Coverage: 0.8633 (86.33%)
- Value score: Not reported

### `nws18_event_relevance`

Integer from 0 to 100 indicating the event’s relevance within the story

- Field type: `VECTOR`
- Dataset: `news18` (Ravenpack News Data)
- Category: News
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 540
- Alphas generated: 992
- Coverage: 1 (100.00%)
- Value score: Not reported

### `nws18_event_relevance_fast_d1`

Integer from 0 to 100 indicating the event’s relevance within the story

- Field type: `VECTOR`
- Dataset: `news18` (Ravenpack News Data)
- Category: News
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 35
- Alphas generated: 38
- Coverage: 0.8607 (86.07%)
- Value score: Not reported

### `nws18_event_similarity_days`

Number of days since a similar event was last detected within the past 365 days, up to 5 decimals

- Field type: `VECTOR`
- Dataset: `news18` (Ravenpack News Data)
- Category: News
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 358
- Alphas generated: 695
- Coverage: 0.8999 (89.99%)
- Value score: Not reported

### `nws18_ghc_lna`

Change in analyst recommendation

- Field type: `VECTOR`
- Dataset: `news18` (Ravenpack News Data)
- Category: News
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 650
- Alphas generated: 1,599
- Coverage: 0.903 (90.30%)
- Value score: Not reported

### `nws18_nip`

Narrative impact score in [-1, 1] estimating the news item’s short-term market impact (e.g., next two hours)

- Field type: `VECTOR`
- Dataset: `news18` (Ravenpack News Data)
- Category: News
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 365
- Alphas generated: 1,357
- Coverage: 0.903 (90.30%)
- Value score: Not reported

### `nws18_qcm`

News sentiment of relevant news with high confidence

- Field type: `VECTOR`
- Dataset: `news18` (Ravenpack News Data)
- Category: News
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 332
- Alphas generated: 725
- Coverage: 1 (100.00%)
- Value score: Not reported

### `nws18_qep`

Equities sentiment polarity score derived from positive/negative words in news (typically -1, 0, +1)

- Field type: `VECTOR`
- Dataset: `news18` (Ravenpack News Data)
- Category: News
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 320
- Alphas generated: 1,024
- Coverage: 1 (100.00%)
- Value score: Not reported

### `nws18_qep_fast_d1`

Equities sentiment polarity score derived from positive/negative words in news (typically -1, 0, +1)

- Field type: `VECTOR`
- Dataset: `news18` (Ravenpack News Data)
- Category: News
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 4
- Alphas generated: 5
- Coverage: 0.8633 (86.33%)
- Value score: Not reported

### `nws18_qmb`

Editorials and commentary score indicating stance or sentiment (-1, 0, +1)

- Field type: `VECTOR`
- Dataset: `news18` (Ravenpack News Data)
- Category: News
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 178
- Alphas generated: 509
- Coverage: 1 (100.00%)
- Value score: Not reported

### `nws18_qmb_fast_d1`

Editorials and commentary score indicating stance or sentiment (-1, 0, +1)

- Field type: `VECTOR`
- Dataset: `news18` (Ravenpack News Data)
- Category: News
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 6
- Alphas generated: 10
- Coverage: 1 (100.00%)
- Value score: Not reported

### `nws18_relevance`

Score from 0 to 100 indicating how strongly the entity is related to the story higher is more relevant

- Field type: `VECTOR`
- Dataset: `news18` (Ravenpack News Data)
- Category: News
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 316
- Alphas generated: 729
- Coverage: 1 (100.00%)
- Value score: Not reported

### `nws18_relevance_fast_d1`

Score from 0 to 100 indicating how strongly the entity is related to the story higher is more relevant

- Field type: `VECTOR`
- Dataset: `news18` (Ravenpack News Data)
- Category: News
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 36
- Alphas generated: 43
- Coverage: 0.8633 (86.33%)
- Value score: Not reported

### `nws18_ssc`

Granular sentiment score from -1.00 to +1.00 for the story, combining multiple sentiment analysis techniques

- Field type: `VECTOR`
- Dataset: `news18` (Ravenpack News Data)
- Category: News
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 354
- Alphas generated: 786
- Coverage: 1 (100.00%)
- Value score: Not reported

### `nws18_ssc_fast_d1`

Granular sentiment score from -1.00 to +1.00 for the story, combining multiple sentiment analysis techniques

- Field type: `VECTOR`
- Dataset: `news18` (Ravenpack News Data)
- Category: News
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 16
- Alphas generated: 18
- Coverage: 0.8633 (86.33%)
- Value score: Not reported

### `nws18_sse`

Continuous sentiment score between -1.00 and +1.00 for the entity-event

- Field type: `VECTOR`
- Dataset: `news18` (Ravenpack News Data)
- Category: News
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 173
- Alphas generated: 419
- Coverage: 0.8999 (89.99%)
- Value score: Not reported

### `reporting_period_end_date_utc`

The UTC date marking the end of the reporting period for the event.

- Field type: `VECTOR`
- Dataset: `news18` (Ravenpack News Data)
- Category: News
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 18
- Alphas generated: 19
- Coverage: 0.9986 (99.86%)
- Value score: Not reported

### `reporting_period_end_date_utc_fast_d1`

The UTC date marking the end of the reporting period for the event.

- Field type: `VECTOR`
- Dataset: `news18` (Ravenpack News Data)
- Category: News
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 43
- Alphas generated: 48
- Coverage: 0.9983 (99.83%)
- Value score: Not reported

### `reporting_period_end_time_utc`

The UTC timestamp marking the end of the reporting period for the event.

- Field type: `VECTOR`
- Dataset: `news18` (Ravenpack News Data)
- Category: News
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 111
- Alphas generated: 141
- Coverage: 0.9986 (99.86%)
- Value score: Not reported

### `reporting_period_end_time_utc_fast_d1`

The UTC timestamp marking the end of the reporting period for the event.

- Field type: `VECTOR`
- Dataset: `news18` (Ravenpack News Data)
- Category: News
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 143
- Alphas generated: 198
- Coverage: 0.9983 (99.83%)
- Value score: Not reported

### `reporting_period_start_date_utc`

The UTC date marking the beginning of the reporting period for the event.

- Field type: `VECTOR`
- Dataset: `news18` (Ravenpack News Data)
- Category: News
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 67
- Alphas generated: 106
- Coverage: 0.8895 (88.95%)
- Value score: Not reported

### `reporting_period_start_time_utc`

The UTC timestamp marking the beginning of the reporting period for the event.

- Field type: `VECTOR`
- Dataset: `news18` (Ravenpack News Data)
- Category: News
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 66
- Alphas generated: 92
- Coverage: 0.9986 (99.86%)
- Value score: Not reported

### `reporting_period_start_time_utc_fast_d1`

The UTC timestamp marking the beginning of the reporting period for the event.

- Field type: `VECTOR`
- Dataset: `news18` (Ravenpack News Data)
- Category: News
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 95
- Alphas generated: 130
- Coverage: 0.9983 (99.83%)
- Value score: Not reported

### `rp_css_assets`

Composite sentiment score of assets news

- Field type: `MATRIX`
- Dataset: `news18` (Ravenpack News Data)
- Category: News
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 591
- Alphas generated: 1,159
- Coverage: 0.5 (50.00%)
- Value score: Not reported

### `rp_css_business`

Composite sentiment score of business-related news

- Field type: `MATRIX`
- Dataset: `news18` (Ravenpack News Data)
- Category: News
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1,327
- Alphas generated: 3,903
- Coverage: 0.5 (50.00%)
- Value score: Not reported

### `rp_css_credit`

Composite sentiment score of credit news

- Field type: `MATRIX`
- Dataset: `news18` (Ravenpack News Data)
- Category: News
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 213
- Alphas generated: 384
- Coverage: 0.5 (50.00%)
- Value score: Not reported

### `rp_css_credit_ratings`

Composite sentiment score of credit ratings news

- Field type: `MATRIX`
- Dataset: `news18` (Ravenpack News Data)
- Category: News
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 406
- Alphas generated: 1,344
- Coverage: 0.5 (50.00%)
- Value score: Not reported

### `rp_css_dividends`

Composite sentiment score of dividends news

- Field type: `MATRIX`
- Dataset: `news18` (Ravenpack News Data)
- Category: News
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 101
- Alphas generated: 212
- Coverage: 0.5 (50.00%)
- Value score: Not reported

### `rp_css_earnings`

Composite sentiment score of earnings news

- Field type: `MATRIX`
- Dataset: `news18` (Ravenpack News Data)
- Category: News
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 879
- Alphas generated: 1,968
- Coverage: 0.5 (50.00%)
- Value score: Not reported

### `rp_css_equity`

Composite sentiment score of equity action news

- Field type: `MATRIX`
- Dataset: `news18` (Ravenpack News Data)
- Category: News
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 417
- Alphas generated: 1,016
- Coverage: 0.5 (50.00%)
- Value score: Not reported

### `rp_css_insider`

Composite sentiment score of insider trading news

- Field type: `MATRIX`
- Dataset: `news18` (Ravenpack News Data)
- Category: News
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 298
- Alphas generated: 621
- Coverage: 0.5 (50.00%)
- Value score: Not reported

### `rp_css_inverstor`

Composite sentiment score of investor relations news

- Field type: `MATRIX`
- Dataset: `news18` (Ravenpack News Data)
- Category: News
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 746
- Alphas generated: 1,903
- Coverage: 0.5 (50.00%)
- Value score: Not reported

### `rp_css_labor`

Composite sentiment score of labor issues news

- Field type: `MATRIX`
- Dataset: `news18` (Ravenpack News Data)
- Category: News
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 275
- Alphas generated: 527
- Coverage: 0.5 (50.00%)
- Value score: Not reported

### `rp_css_legal`

Composite sentiment score of legal news

- Field type: `MATRIX`
- Dataset: `news18` (Ravenpack News Data)
- Category: News
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 201
- Alphas generated: 321
- Coverage: 0.5 (50.00%)
- Value score: Not reported

### `rp_css_marketing`

Composite sentiment score of marketing news

- Field type: `MATRIX`
- Dataset: `news18` (Ravenpack News Data)
- Category: News
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 226
- Alphas generated: 654
- Coverage: 0.5 (50.00%)
- Value score: Not reported

### `rp_css_mna`

Composite sentiment score of mergers and acquisitions-related news

- Field type: `MATRIX`
- Dataset: `news18` (Ravenpack News Data)
- Category: News
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 272
- Alphas generated: 648
- Coverage: 0.5 (50.00%)
- Value score: Not reported

### `rp_css_partner`

Composite sentiment score of partnership news

- Field type: `MATRIX`
- Dataset: `news18` (Ravenpack News Data)
- Category: News
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 628
- Alphas generated: 1,105
- Coverage: 0.5 (50.00%)
- Value score: Not reported

### `rp_css_price`

Composite sentiment score of stock price news

- Field type: `MATRIX`
- Dataset: `news18` (Ravenpack News Data)
- Category: News
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 747
- Alphas generated: 1,429
- Coverage: 0.5 (50.00%)
- Value score: Not reported

### `rp_css_product`

Composite sentiment score of product and service-related news

- Field type: `MATRIX`
- Dataset: `news18` (Ravenpack News Data)
- Category: News
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 484
- Alphas generated: 903
- Coverage: 0.5 (50.00%)
- Value score: Not reported

### `rp_css_ptg`

Composite sentiment score of price target news

- Field type: `MATRIX`
- Dataset: `news18` (Ravenpack News Data)
- Category: News
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 610
- Alphas generated: 1,021
- Coverage: 0.5 (50.00%)
- Value score: Not reported

### `rp_css_ratings`

Composite sentiment score of analyst ratings-related news

- Field type: `MATRIX`
- Dataset: `news18` (Ravenpack News Data)
- Category: News
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1,228
- Alphas generated: 2,293
- Coverage: 0.5 (50.00%)
- Value score: Not reported

### `rp_css_revenue`

Composite sentiment score of revenue news

- Field type: `MATRIX`
- Dataset: `news18` (Ravenpack News Data)
- Category: News
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 670
- Alphas generated: 1,336
- Coverage: 0.5 (50.00%)
- Value score: Not reported

### `rp_css_society`

Composite sentiment score of society-related news

- Field type: `MATRIX`
- Dataset: `news18` (Ravenpack News Data)
- Category: News
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 121
- Alphas generated: 183
- Coverage: 0.5 (50.00%)
- Value score: Not reported

### `rp_css_technical`

Composite sentiment score based on technical analysis

- Field type: `MATRIX`
- Dataset: `news18` (Ravenpack News Data)
- Category: News
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 271
- Alphas generated: 354
- Coverage: 0.5 (50.00%)
- Value score: Not reported

### `rp_ess_assets`

Event sentiment score of assets news

- Field type: `MATRIX`
- Dataset: `news18` (Ravenpack News Data)
- Category: News
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 477
- Alphas generated: 726
- Coverage: 0.5 (50.00%)
- Value score: Not reported

### `rp_ess_business`

Event sentiment score of business-related news

- Field type: `MATRIX`
- Dataset: `news18` (Ravenpack News Data)
- Category: News
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 312
- Alphas generated: 927
- Coverage: 0.5 (50.00%)
- Value score: Not reported

### `rp_ess_credit`

Event sentiment score of credit news

- Field type: `MATRIX`
- Dataset: `news18` (Ravenpack News Data)
- Category: News
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 146
- Alphas generated: 215
- Coverage: 0.5 (50.00%)
- Value score: Not reported

### `rp_ess_credit_ratings`

Event sentiment score of credit ratings news

- Field type: `MATRIX`
- Dataset: `news18` (Ravenpack News Data)
- Category: News
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 327
- Alphas generated: 416
- Coverage: 0.5 (50.00%)
- Value score: Not reported

### `rp_ess_dividends`

Event sentiment score of dividends news

- Field type: `MATRIX`
- Dataset: `news18` (Ravenpack News Data)
- Category: News
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 76
- Alphas generated: 123
- Coverage: 0.5 (50.00%)
- Value score: Not reported

### `rp_ess_earnings`

Event sentiment score of earnings news

- Field type: `MATRIX`
- Dataset: `news18` (Ravenpack News Data)
- Category: News
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 733
- Alphas generated: 1,656
- Coverage: 0.5 (50.00%)
- Value score: Not reported

### `rp_ess_equity`

Event sentiment score of equity action news

- Field type: `MATRIX`
- Dataset: `news18` (Ravenpack News Data)
- Category: News
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 384
- Alphas generated: 670
- Coverage: 0.5 (50.00%)
- Value score: Not reported

### `rp_ess_insider`

Event sentiment score of insider trading news

- Field type: `MATRIX`
- Dataset: `news18` (Ravenpack News Data)
- Category: News
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 327
- Alphas generated: 596
- Coverage: 0.5 (50.00%)
- Value score: Not reported

### `rp_ess_labor`

Event sentiment score of labor issues news

- Field type: `MATRIX`
- Dataset: `news18` (Ravenpack News Data)
- Category: News
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 238
- Alphas generated: 448
- Coverage: 0.5 (50.00%)
- Value score: Not reported

### `rp_ess_legal`

Event sentiment score of legal news

- Field type: `MATRIX`
- Dataset: `news18` (Ravenpack News Data)
- Category: News
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 446
- Alphas generated: 612
- Coverage: 0.5 (50.00%)
- Value score: Not reported

### `rp_ess_mna`

Event sentiment score of mergers and acquisitions-related news

- Field type: `MATRIX`
- Dataset: `news18` (Ravenpack News Data)
- Category: News
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 656
- Alphas generated: 1,348
- Coverage: 0.5 (50.00%)
- Value score: Not reported

### `rp_ess_partner`

Event sentiment score of partnership news

- Field type: `MATRIX`
- Dataset: `news18` (Ravenpack News Data)
- Category: News
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 949
- Alphas generated: 2,019
- Coverage: 0.5 (50.00%)
- Value score: Not reported

### `rp_ess_price`

Event sentiment score of stock price news

- Field type: `MATRIX`
- Dataset: `news18` (Ravenpack News Data)
- Category: News
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 570
- Alphas generated: 1,149
- Coverage: 0.5 (50.00%)
- Value score: Not reported

### `rp_ess_product`

Event sentiment score of product and service-related news

- Field type: `MATRIX`
- Dataset: `news18` (Ravenpack News Data)
- Category: News
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 803
- Alphas generated: 1,326
- Coverage: 0.5 (50.00%)
- Value score: Not reported

### `rp_ess_ptg`

Event sentiment score of price target news

- Field type: `MATRIX`
- Dataset: `news18` (Ravenpack News Data)
- Category: News
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 271
- Alphas generated: 425
- Coverage: 0.5 (50.00%)
- Value score: Not reported

### `rp_ess_ratings`

Event sentiment score of analyst ratings-related news

- Field type: `MATRIX`
- Dataset: `news18` (Ravenpack News Data)
- Category: News
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1,087
- Alphas generated: 2,215
- Coverage: 0.5 (50.00%)
- Value score: Not reported

### `rp_ess_revenue`

Event sentiment score of revenue news

- Field type: `MATRIX`
- Dataset: `news18` (Ravenpack News Data)
- Category: News
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 480
- Alphas generated: 847
- Coverage: 0.5 (50.00%)
- Value score: Not reported

### `rp_ess_society`

Event sentiment score of society-related news

- Field type: `MATRIX`
- Dataset: `news18` (Ravenpack News Data)
- Category: News
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 150
- Alphas generated: 242
- Coverage: 0.5 (50.00%)
- Value score: Not reported

### `rp_ess_technical`

Event sentiment score based on technical analysis

- Field type: `MATRIX`
- Dataset: `news18` (Ravenpack News Data)
- Category: News
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 225
- Alphas generated: 304
- Coverage: 0.5 (50.00%)
- Value score: Not reported

### `rp_nip_assets`

News impact projection of assets news

- Field type: `MATRIX`
- Dataset: `news18` (Ravenpack News Data)
- Category: News
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 482
- Alphas generated: 891
- Coverage: 0.5 (50.00%)
- Value score: Not reported

### `rp_nip_business`

News impact projection of business-related news

- Field type: `MATRIX`
- Dataset: `news18` (Ravenpack News Data)
- Category: News
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 415
- Alphas generated: 1,190
- Coverage: 0.5 (50.00%)
- Value score: Not reported

### `rp_nip_credit`

News impact projection of credit news

- Field type: `MATRIX`
- Dataset: `news18` (Ravenpack News Data)
- Category: News
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 301
- Alphas generated: 511
- Coverage: 0.5 (50.00%)
- Value score: Not reported

### `rp_nip_credit_ratings`

News impact projection of credit ratings news

- Field type: `MATRIX`
- Dataset: `news18` (Ravenpack News Data)
- Category: News
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 84
- Alphas generated: 165
- Coverage: 0.5 (50.00%)
- Value score: Not reported

### `rp_nip_dividends`

News impact projection of dividends news

- Field type: `MATRIX`
- Dataset: `news18` (Ravenpack News Data)
- Category: News
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 92
- Alphas generated: 164
- Coverage: 0.5 (50.00%)
- Value score: Not reported

### `rp_nip_earnings`

News impact projection of earnings news

- Field type: `MATRIX`
- Dataset: `news18` (Ravenpack News Data)
- Category: News
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 541
- Alphas generated: 1,282
- Coverage: 0.5 (50.00%)
- Value score: Not reported

### `rp_nip_equity`

News impact projection of equity action news

- Field type: `MATRIX`
- Dataset: `news18` (Ravenpack News Data)
- Category: News
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 394
- Alphas generated: 855
- Coverage: 0.5 (50.00%)
- Value score: Not reported

### `rp_nip_insider`

News impact projection of insider trading news

- Field type: `MATRIX`
- Dataset: `news18` (Ravenpack News Data)
- Category: News
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 357
- Alphas generated: 745
- Coverage: 0.5 (50.00%)
- Value score: Not reported

### `rp_nip_inverstor`

News impact projection of investor relations news

- Field type: `MATRIX`
- Dataset: `news18` (Ravenpack News Data)
- Category: News
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 870
- Alphas generated: 2,448
- Coverage: 0.5 (50.00%)
- Value score: Not reported

### `rp_nip_labor`

News impact projection of labor issues news

- Field type: `MATRIX`
- Dataset: `news18` (Ravenpack News Data)
- Category: News
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 149
- Alphas generated: 333
- Coverage: 0.5 (50.00%)
- Value score: Not reported

### `rp_nip_legal`

News impact projection of legal news

- Field type: `MATRIX`
- Dataset: `news18` (Ravenpack News Data)
- Category: News
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 109
- Alphas generated: 209
- Coverage: 0.5 (50.00%)
- Value score: Not reported

### `rp_nip_marketing`

News impact projection of marketing news

- Field type: `MATRIX`
- Dataset: `news18` (Ravenpack News Data)
- Category: News
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 153
- Alphas generated: 510
- Coverage: 0.5 (50.00%)
- Value score: Not reported

### `rp_nip_mna`

News impact projection of mergers and acquisitions-related news

- Field type: `MATRIX`
- Dataset: `news18` (Ravenpack News Data)
- Category: News
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 234
- Alphas generated: 513
- Coverage: 0.5 (50.00%)
- Value score: Not reported

### `rp_nip_partner`

News impact projection of partnership news

- Field type: `MATRIX`
- Dataset: `news18` (Ravenpack News Data)
- Category: News
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 221
- Alphas generated: 426
- Coverage: 0.5 (50.00%)
- Value score: Not reported

### `rp_nip_price`

News impact projection of stock price news

- Field type: `MATRIX`
- Dataset: `news18` (Ravenpack News Data)
- Category: News
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 350
- Alphas generated: 707
- Coverage: 0.5 (50.00%)
- Value score: Not reported

### `rp_nip_product`

News impact projection of product and service-related news

- Field type: `MATRIX`
- Dataset: `news18` (Ravenpack News Data)
- Category: News
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 456
- Alphas generated: 927
- Coverage: 0.5 (50.00%)
- Value score: Not reported

### `rp_nip_ptg`

News impact projection of price target news

- Field type: `MATRIX`
- Dataset: `news18` (Ravenpack News Data)
- Category: News
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 313
- Alphas generated: 529
- Coverage: 0.5 (50.00%)
- Value score: Not reported

### `rp_nip_ratings`

News impact projection of analyst ratings-related news

- Field type: `MATRIX`
- Dataset: `news18` (Ravenpack News Data)
- Category: News
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1,158
- Alphas generated: 2,030
- Coverage: 0.5 (50.00%)
- Value score: Not reported

### `rp_nip_revenue`

News impact projection of revenue news

- Field type: `MATRIX`
- Dataset: `news18` (Ravenpack News Data)
- Category: News
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 383
- Alphas generated: 690
- Coverage: 0.5 (50.00%)
- Value score: Not reported

### `rp_nip_society`

News impact projection of society-related news

- Field type: `MATRIX`
- Dataset: `news18` (Ravenpack News Data)
- Category: News
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 81
- Alphas generated: 164
- Coverage: 0.5 (50.00%)
- Value score: Not reported

### `rp_nip_technical`

News impact projection based on technical analysis

- Field type: `MATRIX`
- Dataset: `news18` (Ravenpack News Data)
- Category: News
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 73
- Alphas generated: 159
- Coverage: 0.5 (50.00%)
- Value score: Not reported

### `story_event_record_count`

The total number of event records published for a news story.

- Field type: `VECTOR`
- Dataset: `news18` (Ravenpack News Data)
- Category: News
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 19
- Alphas generated: 22
- Coverage: 0.903 (90.30%)
- Value score: Not reported

### `story_event_record_count_fast_d1`

The total number of event records published for a news story.

- Field type: `VECTOR`
- Dataset: `news18` (Ravenpack News Data)
- Category: News
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 24
- Alphas generated: 40
- Coverage: 1 (100.00%)
- Value score: Not reported

## Cache notes

- This file is an account-specific snapshot of the BRAIN API.
- Run the helper with `--force` to refresh changing descriptions and metrics.
