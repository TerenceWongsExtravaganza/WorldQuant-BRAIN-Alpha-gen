---
dataset_id: "finnews_nlp_scores"
dataset_name: "Transformer Based Financial News Scores"
category: "Other"
instrument_type: "EQUITY"
region: "USA"
universe: "TOP3000"
delay: 1
field_count: 105
generated_at: "2026-07-23T22:51:40+08:00"
---

# Transformer Based Financial News Scores (`finnews_nlp_scores`) data fields

**Category:** Other

This dataset provides daily sentiment and relevance scores for financial news articles using a custom transformer-based natural language processing model. It processes real-time news feeds, extracting and quantifying sentiment, significance, and company-level impact in a structured matrix format. By bridging the gap between raw news data and actionable signals, the dataset enables researchers and portfolio managers to efficiently identify market-moving news and assess its potential effect on asset prices. The sentiment and relevance scores can be used to enhance predictive models for price movements, support event-driven trading strategies, and diversify signal sources across companies and sectors.

## Availability represented by this file

- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`

Every field below was returned by BRAIN for this exact configuration. A field should not be assumed available in other regions, universes, instrument types, or delays unless a corresponding cached file confirms it.

## Dataset metrics

- Fields reported by dataset: 105
- Users: 3
- Alphas generated: 5
- Coverage: 1 (100.00%)
- Value score: 7

## LLM usage guidance

- Use the exact field ID shown in code formatting when generating FASTEXPR.
- Check `Field type` before choosing operators. VECTOR fields normally require a `vec_*` aggregation before scalar time-series or cross-sectional operations.
- Treat adoption and value metrics as research context, not proof of alpha quality.
- Do not use a field outside the configuration documented above without checking another BRAIN response.

## Fields

### `average_negative_sentiment_score_1`

Average (mean) negative sentiment score across all mapped Dow Jones Newswires stories for the stock on that day

- Field type: `MATRIX`
- Dataset: `finnews_nlp_scores` (Transformer Based Financial News Scores)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `average_negative_sentiment_score_2`

Average (mean) negative sentiment polarity score across Dow Jones Newswires stories linked to the stock on that day (GLOBAL, variant 2, D1)

- Field type: `MATRIX`
- Dataset: `finnews_nlp_scores` (Transformer Based Financial News Scores)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `average_negative_sentiment_score_3`

Mean negative polarity score across Dow Jones Newswires stories linked to the stock on that day

- Field type: `MATRIX`
- Dataset: `finnews_nlp_scores` (Transformer Based Financial News Scores)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `average_negative_sentiment_score_4`

Mean negative sentiment (polarity) score across stories mapped to the stock on that day

- Field type: `MATRIX`
- Dataset: `finnews_nlp_scores` (Transformer Based Financial News Scores)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `average_negative_sentiment_score_5`

Average negative sentiment score (0–1) across Dow Jones Newswires stories linked to the stock on that day

- Field type: `MATRIX`
- Dataset: `finnews_nlp_scores` (Transformer Based Financial News Scores)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `average_neutral_sentiment_score_1`

Average (mean) neutral sentiment score across all mapped Dow Jones Newswires stories for the stock on that day

- Field type: `MATRIX`
- Dataset: `finnews_nlp_scores` (Transformer Based Financial News Scores)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `average_neutral_sentiment_score_2`

Average (mean) neutral sentiment polarity score across Dow Jones Newswires stories linked to the stock on that day (GLOBAL, variant 2, D1)

- Field type: `MATRIX`
- Dataset: `finnews_nlp_scores` (Transformer Based Financial News Scores)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `average_neutral_sentiment_score_3`

Mean neutral polarity score across Dow Jones Newswires stories linked to the stock on that day

- Field type: `MATRIX`
- Dataset: `finnews_nlp_scores` (Transformer Based Financial News Scores)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `average_neutral_sentiment_score_4`

Mean neutral sentiment (polarity) score across stories mapped to the stock on that day

- Field type: `MATRIX`
- Dataset: `finnews_nlp_scores` (Transformer Based Financial News Scores)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `average_neutral_sentiment_score_5`

Average neutral sentiment score (0–1) across Dow Jones Newswires stories linked to the stock on that day

- Field type: `MATRIX`
- Dataset: `finnews_nlp_scores` (Transformer Based Financial News Scores)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `average_positive_sentiment_score_1`

Average (mean) positive sentiment score across all mapped Dow Jones Newswires stories for the stock on that day

- Field type: `MATRIX`
- Dataset: `finnews_nlp_scores` (Transformer Based Financial News Scores)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `average_positive_sentiment_score_2`

Average (mean) positive sentiment polarity score across Dow Jones Newswires stories linked to the stock on that day (GLOBAL, variant 2, D1)

- Field type: `MATRIX`
- Dataset: `finnews_nlp_scores` (Transformer Based Financial News Scores)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `average_positive_sentiment_score_3`

Mean positive polarity score across Dow Jones Newswires stories linked to the stock on that day

- Field type: `MATRIX`
- Dataset: `finnews_nlp_scores` (Transformer Based Financial News Scores)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `average_positive_sentiment_score_4`

Mean positive sentiment (polarity) score across stories mapped to the stock on that day

- Field type: `MATRIX`
- Dataset: `finnews_nlp_scores` (Transformer Based Financial News Scores)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `average_positive_sentiment_score_5`

Average positive sentiment score (0–1) across Dow Jones Newswires stories linked to the stock on that day

- Field type: `MATRIX`
- Dataset: `finnews_nlp_scores` (Transformer Based Financial News Scores)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `lower_confidence_negative_sentiment_1`

Lower 95% confidence bound for the daily mean negative sentiment score (polarity in [0,1]) across Dow Jones Newswires stories linked to the stock

- Field type: `MATRIX`
- Dataset: `finnews_nlp_scores` (Transformer Based Financial News Scores)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `lower_confidence_negative_sentiment_2`

Lower 95% confidence bound for the mean negative sentiment polarity score for the stock on that day (GLOBAL, variant 2, D1)

- Field type: `MATRIX`
- Dataset: `finnews_nlp_scores` (Transformer Based Financial News Scores)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `lower_confidence_negative_sentiment_3`

Lower 95% confidence bound for the mean negative polarity score for the stock that day

- Field type: `MATRIX`
- Dataset: `finnews_nlp_scores` (Transformer Based Financial News Scores)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `lower_confidence_negative_sentiment_4`

Lower bound of the 95% confidence interval for the mean negative sentiment (polarity) score across stories mapped to the stock on that day

- Field type: `MATRIX`
- Dataset: `finnews_nlp_scores` (Transformer Based Financial News Scores)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `lower_confidence_negative_sentiment_5`

Lower 95% confidence bound for the mean negative sentiment score (0–1) for a given stock and day, computed from Dow Jones Newswires stories linked to the stock

- Field type: `MATRIX`
- Dataset: `finnews_nlp_scores` (Transformer Based Financial News Scores)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 1 (100.00%)
- Value score: Not reported

### `lower_confidence_neutral_sentiment_1`

Lower 95% confidence bound for the daily mean neutral sentiment score (polarity in [0,1]) across Dow Jones Newswires stories linked to the stock

- Field type: `MATRIX`
- Dataset: `finnews_nlp_scores` (Transformer Based Financial News Scores)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `lower_confidence_neutral_sentiment_2`

Lower 95% confidence bound for the mean neutral sentiment polarity score for the stock on that day (GLOBAL, variant 2, D1)

- Field type: `MATRIX`
- Dataset: `finnews_nlp_scores` (Transformer Based Financial News Scores)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 1 (100.00%)
- Value score: Not reported

### `lower_confidence_neutral_sentiment_3`

Lower 95% confidence bound for the mean neutral polarity score for the stock that day

- Field type: `MATRIX`
- Dataset: `finnews_nlp_scores` (Transformer Based Financial News Scores)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `lower_confidence_neutral_sentiment_4`

Lower bound of the 95% confidence interval for the mean neutral sentiment (polarity) score across stories mapped to the stock on that day

- Field type: `MATRIX`
- Dataset: `finnews_nlp_scores` (Transformer Based Financial News Scores)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `lower_confidence_neutral_sentiment_5`

Lower 95% confidence bound for the mean neutral sentiment score (0–1) for a given stock and day, computed from Dow Jones Newswires stories linked to the stock

- Field type: `MATRIX`
- Dataset: `finnews_nlp_scores` (Transformer Based Financial News Scores)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `lower_confidence_positive_sentiment_1`

Lower 95% confidence bound for the daily mean positive sentiment score (polarity in [0,1]) across Dow Jones Newswires stories linked to the stock

- Field type: `MATRIX`
- Dataset: `finnews_nlp_scores` (Transformer Based Financial News Scores)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `lower_confidence_positive_sentiment_2`

Lower 95% confidence bound for the mean positive sentiment polarity score for the stock on that day (GLOBAL, variant 2, D1)

- Field type: `MATRIX`
- Dataset: `finnews_nlp_scores` (Transformer Based Financial News Scores)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `lower_confidence_positive_sentiment_3`

Lower 95% confidence bound for the mean positive polarity score for the stock that day

- Field type: `MATRIX`
- Dataset: `finnews_nlp_scores` (Transformer Based Financial News Scores)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `lower_confidence_positive_sentiment_4`

Lower bound of the 95% confidence interval for the mean positive sentiment (polarity) score across stories mapped to the stock on that day

- Field type: `MATRIX`
- Dataset: `finnews_nlp_scores` (Transformer Based Financial News Scores)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `lower_confidence_positive_sentiment_5`

Lower 95% confidence bound for the mean positive sentiment score (0–1) for a given stock and day, computed from Dow Jones Newswires stories linked to the stock

- Field type: `MATRIX`
- Dataset: `finnews_nlp_scores` (Transformer Based Financial News Scores)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `maximum_negative_sentiment_score_2`

Maximum negative sentiment polarity score among Dow Jones Newswires stories linked to the stock on that day (GLOBAL, variant 2, D1)

- Field type: `MATRIX`
- Dataset: `finnews_nlp_scores` (Transformer Based Financial News Scores)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `maximum_negative_sentiment_score_3`

Maximum negative polarity score among those stories for the stock that day

- Field type: `MATRIX`
- Dataset: `finnews_nlp_scores` (Transformer Based Financial News Scores)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `maximum_negative_sentiment_score_4`

Maximum negative sentiment (polarity) score among stories mapped to the stock on that day

- Field type: `MATRIX`
- Dataset: `finnews_nlp_scores` (Transformer Based Financial News Scores)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `maximum_negative_sentiment_score_5`

Maximum negative sentiment score (0–1) observed among Dow Jones Newswires stories linked to the stock on that day

- Field type: `MATRIX`
- Dataset: `finnews_nlp_scores` (Transformer Based Financial News Scores)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `maximum_negative_sentiment_score_6`

Maximum negative sentiment score observed among Dow Jones Newswires stories for the stock on that day

- Field type: `MATRIX`
- Dataset: `finnews_nlp_scores` (Transformer Based Financial News Scores)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `maximum_neutral_sentiment_score_1`

Maximum neutral sentiment score observed among Dow Jones Newswires stories for the stock on that day

- Field type: `MATRIX`
- Dataset: `finnews_nlp_scores` (Transformer Based Financial News Scores)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `maximum_neutral_sentiment_score_2`

Maximum neutral sentiment polarity score among Dow Jones Newswires stories linked to the stock on that day (GLOBAL, variant 2, D1)

- Field type: `MATRIX`
- Dataset: `finnews_nlp_scores` (Transformer Based Financial News Scores)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `maximum_neutral_sentiment_score_3`

Maximum neutral polarity score among those stories for the stock that day

- Field type: `MATRIX`
- Dataset: `finnews_nlp_scores` (Transformer Based Financial News Scores)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `maximum_neutral_sentiment_score_4`

Maximum neutral sentiment (polarity) score among stories mapped to the stock on that day

- Field type: `MATRIX`
- Dataset: `finnews_nlp_scores` (Transformer Based Financial News Scores)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `maximum_neutral_sentiment_score_5`

Maximum neutral sentiment score (0–1) observed among Dow Jones Newswires stories linked to the stock on that day

- Field type: `MATRIX`
- Dataset: `finnews_nlp_scores` (Transformer Based Financial News Scores)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `maximum_positive_sentiment_score_2`

Maximum positive sentiment polarity score among Dow Jones Newswires stories linked to the stock on that day (GLOBAL, variant 2, D1)

- Field type: `MATRIX`
- Dataset: `finnews_nlp_scores` (Transformer Based Financial News Scores)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `maximum_positive_sentiment_score_3`

Maximum positive polarity score among those stories for the stock that day

- Field type: `MATRIX`
- Dataset: `finnews_nlp_scores` (Transformer Based Financial News Scores)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `maximum_positive_sentiment_score_4`

Maximum positive sentiment (polarity) score among stories mapped to the stock on that day

- Field type: `MATRIX`
- Dataset: `finnews_nlp_scores` (Transformer Based Financial News Scores)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `maximum_positive_sentiment_score_5`

Maximum positive sentiment score (0–1) observed among Dow Jones Newswires stories linked to the stock on that day

- Field type: `MATRIX`
- Dataset: `finnews_nlp_scores` (Transformer Based Financial News Scores)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `maximum_positive_sentiment_score_6`

Maximum positive sentiment score observed among Dow Jones Newswires stories for the stock on that day

- Field type: `MATRIX`
- Dataset: `finnews_nlp_scores` (Transformer Based Financial News Scores)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `median_negative_sentiment_score_1`

Median of negative sentiment scores across all mapped Dow Jones Newswires stories for the stock on that day

- Field type: `MATRIX`
- Dataset: `finnews_nlp_scores` (Transformer Based Financial News Scores)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `median_negative_sentiment_score_2`

Median negative sentiment polarity score across Dow Jones Newswires stories linked to the stock on that day (GLOBAL, variant 2, D1)

- Field type: `MATRIX`
- Dataset: `finnews_nlp_scores` (Transformer Based Financial News Scores)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `median_negative_sentiment_score_3`

Median of negative polarity scores across Dow Jones Newswires stories linked to the stock on that day

- Field type: `MATRIX`
- Dataset: `finnews_nlp_scores` (Transformer Based Financial News Scores)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `median_negative_sentiment_score_4`

Median of negative sentiment (polarity) scores across stories mapped to the stock on that day

- Field type: `MATRIX`
- Dataset: `finnews_nlp_scores` (Transformer Based Financial News Scores)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `median_negative_sentiment_score_5`

Median negative sentiment score (0–1) across Dow Jones Newswires stories linked to the stock on that day

- Field type: `MATRIX`
- Dataset: `finnews_nlp_scores` (Transformer Based Financial News Scores)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `median_neutral_sentiment_score_1`

Median of neutral sentiment scores across all mapped Dow Jones Newswires stories for the stock on that day

- Field type: `MATRIX`
- Dataset: `finnews_nlp_scores` (Transformer Based Financial News Scores)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `median_neutral_sentiment_score_2`

Median neutral sentiment polarity score across Dow Jones Newswires stories linked to the stock on that day (GLOBAL, variant 2, D1)

- Field type: `MATRIX`
- Dataset: `finnews_nlp_scores` (Transformer Based Financial News Scores)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `median_neutral_sentiment_score_3`

Median of neutral polarity scores across Dow Jones Newswires stories linked to the stock on that day

- Field type: `MATRIX`
- Dataset: `finnews_nlp_scores` (Transformer Based Financial News Scores)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `median_neutral_sentiment_score_4`

Median of neutral sentiment (polarity) scores across stories mapped to the stock on that day

- Field type: `MATRIX`
- Dataset: `finnews_nlp_scores` (Transformer Based Financial News Scores)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `median_neutral_sentiment_score_5`

Median neutral sentiment score (0–1) across Dow Jones Newswires stories linked to the stock on that day

- Field type: `MATRIX`
- Dataset: `finnews_nlp_scores` (Transformer Based Financial News Scores)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `median_positive_sentiment_score_1`

Median of positive sentiment scores across all mapped Dow Jones Newswires stories for the stock on that day

- Field type: `MATRIX`
- Dataset: `finnews_nlp_scores` (Transformer Based Financial News Scores)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `median_positive_sentiment_score_2`

Median positive sentiment polarity score across Dow Jones Newswires stories linked to the stock on that day (GLOBAL, variant 2, D1)

- Field type: `MATRIX`
- Dataset: `finnews_nlp_scores` (Transformer Based Financial News Scores)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `median_positive_sentiment_score_3`

Median of positive polarity scores across Dow Jones Newswires stories linked to the stock on that day

- Field type: `MATRIX`
- Dataset: `finnews_nlp_scores` (Transformer Based Financial News Scores)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `median_positive_sentiment_score_4`

Median of positive sentiment (polarity) scores across stories mapped to the stock on that day

- Field type: `MATRIX`
- Dataset: `finnews_nlp_scores` (Transformer Based Financial News Scores)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `median_positive_sentiment_score_5`

Median positive sentiment score (0–1) across Dow Jones Newswires stories linked to the stock on that day

- Field type: `MATRIX`
- Dataset: `finnews_nlp_scores` (Transformer Based Financial News Scores)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `minimum_negative_sentiment_score_1`

Minimum negative sentiment score observed among Dow Jones Newswires stories for the stock on that day

- Field type: `MATRIX`
- Dataset: `finnews_nlp_scores` (Transformer Based Financial News Scores)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `minimum_negative_sentiment_score_2`

Minimum negative sentiment polarity score among Dow Jones Newswires stories linked to the stock on that day (GLOBAL, variant 2, D1)

- Field type: `MATRIX`
- Dataset: `finnews_nlp_scores` (Transformer Based Financial News Scores)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `minimum_negative_sentiment_score_3`

Minimum negative polarity score among those stories for the stock that day

- Field type: `MATRIX`
- Dataset: `finnews_nlp_scores` (Transformer Based Financial News Scores)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `minimum_negative_sentiment_score_4`

Minimum negative sentiment (polarity) score among stories mapped to the stock on that day

- Field type: `MATRIX`
- Dataset: `finnews_nlp_scores` (Transformer Based Financial News Scores)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `minimum_negative_sentiment_score_5`

Minimum negative sentiment score (0–1) observed among Dow Jones Newswires stories linked to the stock on that day

- Field type: `MATRIX`
- Dataset: `finnews_nlp_scores` (Transformer Based Financial News Scores)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `minimum_neutral_sentiment_score_1`

Minimum neutral sentiment score observed among Dow Jones Newswires stories for the stock on that day

- Field type: `MATRIX`
- Dataset: `finnews_nlp_scores` (Transformer Based Financial News Scores)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `minimum_neutral_sentiment_score_2`

Minimum neutral sentiment polarity score among Dow Jones Newswires stories linked to the stock on that day (GLOBAL, variant 2, D1)

- Field type: `MATRIX`
- Dataset: `finnews_nlp_scores` (Transformer Based Financial News Scores)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `minimum_neutral_sentiment_score_3`

Minimum neutral polarity score among those stories for the stock that day

- Field type: `MATRIX`
- Dataset: `finnews_nlp_scores` (Transformer Based Financial News Scores)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `minimum_neutral_sentiment_score_4`

Minimum neutral sentiment (polarity) score among stories mapped to the stock on that day

- Field type: `MATRIX`
- Dataset: `finnews_nlp_scores` (Transformer Based Financial News Scores)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `minimum_neutral_sentiment_score_5`

Minimum neutral sentiment score (0–1) observed among Dow Jones Newswires stories linked to the stock on that day

- Field type: `MATRIX`
- Dataset: `finnews_nlp_scores` (Transformer Based Financial News Scores)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `minimum_positive_sentiment_score_2`

Minimum positive sentiment polarity score among Dow Jones Newswires stories linked to the stock on that day (GLOBAL, variant 2, D1)

- Field type: `MATRIX`
- Dataset: `finnews_nlp_scores` (Transformer Based Financial News Scores)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `minimum_positive_sentiment_score_3`

Minimum positive polarity score among those stories for the stock that day

- Field type: `MATRIX`
- Dataset: `finnews_nlp_scores` (Transformer Based Financial News Scores)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `minimum_positive_sentiment_score_4`

Minimum positive sentiment (polarity) score among stories mapped to the stock on that day

- Field type: `MATRIX`
- Dataset: `finnews_nlp_scores` (Transformer Based Financial News Scores)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `minimum_positive_sentiment_score_5`

Minimum positive sentiment score (0–1) observed among Dow Jones Newswires stories linked to the stock on that day

- Field type: `MATRIX`
- Dataset: `finnews_nlp_scores` (Transformer Based Financial News Scores)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `minimum_positive_sentiment_score_6`

Minimum positive sentiment score observed among Dow Jones Newswires stories for the stock on that day

- Field type: `MATRIX`
- Dataset: `finnews_nlp_scores` (Transformer Based Financial News Scores)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `stddev_negative_sentiment_score_1`

Standard deviation of negative sentiment scores across Dow Jones Newswires stories for the stock on that day

- Field type: `MATRIX`
- Dataset: `finnews_nlp_scores` (Transformer Based Financial News Scores)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `stddev_negative_sentiment_score_2`

Standard deviation of negative sentiment polarity scores across Dow Jones Newswires stories linked to the stock on that day (GLOBAL, variant 2, D1)

- Field type: `MATRIX`
- Dataset: `finnews_nlp_scores` (Transformer Based Financial News Scores)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 1 (100.00%)
- Value score: Not reported

### `stddev_negative_sentiment_score_3`

Standard deviation of negative polarity scores across those stories for the stock that day

- Field type: `MATRIX`
- Dataset: `finnews_nlp_scores` (Transformer Based Financial News Scores)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `stddev_negative_sentiment_score_4`

Standard deviation of negative sentiment (polarity) scores across stories mapped to the stock on that day

- Field type: `MATRIX`
- Dataset: `finnews_nlp_scores` (Transformer Based Financial News Scores)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `stddev_negative_sentiment_score_5`

Standard deviation of negative sentiment scores (0–1) across Dow Jones Newswires stories linked to the stock on that day

- Field type: `MATRIX`
- Dataset: `finnews_nlp_scores` (Transformer Based Financial News Scores)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `stddev_neutral_sentiment_score_2`

Standard deviation of neutral sentiment polarity scores across Dow Jones Newswires stories linked to the stock on that day (GLOBAL, variant 2, D1)

- Field type: `MATRIX`
- Dataset: `finnews_nlp_scores` (Transformer Based Financial News Scores)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `stddev_neutral_sentiment_score_3`

Standard deviation of neutral polarity scores across those stories for the stock that day

- Field type: `MATRIX`
- Dataset: `finnews_nlp_scores` (Transformer Based Financial News Scores)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `stddev_neutral_sentiment_score_4`

Standard deviation of neutral sentiment (polarity) scores across stories mapped to the stock on that day

- Field type: `MATRIX`
- Dataset: `finnews_nlp_scores` (Transformer Based Financial News Scores)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `stddev_neutral_sentiment_score_5`

Standard deviation of neutral sentiment scores (0–1) across Dow Jones Newswires stories linked to the stock on that day

- Field type: `MATRIX`
- Dataset: `finnews_nlp_scores` (Transformer Based Financial News Scores)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `stddev_neutral_sentiment_score_6`

Standard deviation of neutral sentiment scores across Dow Jones Newswires stories for the stock on that day

- Field type: `MATRIX`
- Dataset: `finnews_nlp_scores` (Transformer Based Financial News Scores)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `stddev_positive_sentiment_score_2`

Standard deviation of positive sentiment polarity scores across Dow Jones Newswires stories linked to the stock on that day (GLOBAL, variant 2, D1)

- Field type: `MATRIX`
- Dataset: `finnews_nlp_scores` (Transformer Based Financial News Scores)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `stddev_positive_sentiment_score_3`

Standard deviation of positive polarity scores across those stories for the stock that day

- Field type: `MATRIX`
- Dataset: `finnews_nlp_scores` (Transformer Based Financial News Scores)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `stddev_positive_sentiment_score_4`

Standard deviation of positive sentiment (polarity) scores across stories mapped to the stock on that day

- Field type: `MATRIX`
- Dataset: `finnews_nlp_scores` (Transformer Based Financial News Scores)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `stddev_positive_sentiment_score_5`

Standard deviation of positive sentiment scores (0–1) across Dow Jones Newswires stories linked to the stock on that day

- Field type: `MATRIX`
- Dataset: `finnews_nlp_scores` (Transformer Based Financial News Scores)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 2
- Coverage: 1 (100.00%)
- Value score: Not reported

### `stddev_positive_sentiment_score_6`

Standard deviation of positive sentiment scores across Dow Jones Newswires stories for the stock on that day

- Field type: `MATRIX`
- Dataset: `finnews_nlp_scores` (Transformer Based Financial News Scores)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `upper_confidence_negative_sentiment_1`

Upper 95% confidence bound for the daily mean negative sentiment score (polarity in [0,1]) across Dow Jones Newswires stories linked to the stock

- Field type: `MATRIX`
- Dataset: `finnews_nlp_scores` (Transformer Based Financial News Scores)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 1 (100.00%)
- Value score: Not reported

### `upper_confidence_negative_sentiment_2`

Upper 95% confidence bound for the mean negative sentiment polarity score for the stock on that day (GLOBAL, variant 2, D1)

- Field type: `MATRIX`
- Dataset: `finnews_nlp_scores` (Transformer Based Financial News Scores)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `upper_confidence_negative_sentiment_3`

Upper 95% confidence bound for the mean negative polarity score for the stock that day

- Field type: `MATRIX`
- Dataset: `finnews_nlp_scores` (Transformer Based Financial News Scores)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `upper_confidence_negative_sentiment_4`

Upper bound of the 95% confidence interval for the mean negative sentiment (polarity) score across stories mapped to the stock on that day

- Field type: `MATRIX`
- Dataset: `finnews_nlp_scores` (Transformer Based Financial News Scores)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 1 (100.00%)
- Value score: Not reported

### `upper_confidence_negative_sentiment_5`

Upper 95% confidence bound for the mean negative sentiment score (0–1) for a given stock and day, computed from Dow Jones Newswires stories

- Field type: `MATRIX`
- Dataset: `finnews_nlp_scores` (Transformer Based Financial News Scores)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 1 (100.00%)
- Value score: Not reported

### `upper_confidence_neutral_sentiment_1`

Upper 95% confidence bound for the daily mean neutral sentiment score (polarity in [0,1]) across Dow Jones Newswires stories linked to the stock

- Field type: `MATRIX`
- Dataset: `finnews_nlp_scores` (Transformer Based Financial News Scores)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `upper_confidence_neutral_sentiment_2`

Upper 95% confidence bound for the mean neutral sentiment polarity score for the stock on that day (GLOBAL, variant 2, D1)

- Field type: `MATRIX`
- Dataset: `finnews_nlp_scores` (Transformer Based Financial News Scores)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 1 (100.00%)
- Value score: Not reported

### `upper_confidence_neutral_sentiment_3`

Upper 95% confidence bound for the mean neutral polarity score for the stock that day

- Field type: `MATRIX`
- Dataset: `finnews_nlp_scores` (Transformer Based Financial News Scores)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `upper_confidence_neutral_sentiment_4`

Upper bound of the 95% confidence interval for the mean neutral sentiment (polarity) score across Dow Jones Newswires stories mapped to the stock on that day

- Field type: `MATRIX`
- Dataset: `finnews_nlp_scores` (Transformer Based Financial News Scores)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `upper_confidence_neutral_sentiment_5`

Upper 95% confidence bound for the mean neutral sentiment score (0–1) for a given stock and day, computed from Dow Jones Newswires stories

- Field type: `MATRIX`
- Dataset: `finnews_nlp_scores` (Transformer Based Financial News Scores)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `upper_confidence_positive_sentiment_1`

Upper 95% confidence bound for the daily mean positive sentiment score (polarity in [0,1]) across Dow Jones Newswires stories linked to the stock

- Field type: `MATRIX`
- Dataset: `finnews_nlp_scores` (Transformer Based Financial News Scores)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `upper_confidence_positive_sentiment_2`

Upper 95% confidence bound for the mean positive sentiment polarity score for the stock on that day (GLOBAL, variant 2, D1)

- Field type: `MATRIX`
- Dataset: `finnews_nlp_scores` (Transformer Based Financial News Scores)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `upper_confidence_positive_sentiment_3`

Upper 95% confidence bound for the mean positive polarity score for the stock that day

- Field type: `MATRIX`
- Dataset: `finnews_nlp_scores` (Transformer Based Financial News Scores)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `upper_confidence_positive_sentiment_4`

Upper bound of the 95% confidence interval for the mean positive sentiment (polarity) score across stories mapped to the stock on that day

- Field type: `MATRIX`
- Dataset: `finnews_nlp_scores` (Transformer Based Financial News Scores)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

### `upper_confidence_positive_sentiment_5`

Upper 95% confidence bound for the mean positive sentiment score (0–1) for a given stock and day, computed from Dow Jones Newswires stories

- Field type: `MATRIX`
- Dataset: `finnews_nlp_scores` (Transformer Based Financial News Scores)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 1 (100.00%)
- Value score: Not reported

## Cache notes

- This file is an account-specific snapshot of the BRAIN API.
- Run the helper with `--force` to refresh changing descriptions and metrics.
