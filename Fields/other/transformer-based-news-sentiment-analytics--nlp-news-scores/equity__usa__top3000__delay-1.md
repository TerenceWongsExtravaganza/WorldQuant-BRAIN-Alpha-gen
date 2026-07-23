---
dataset_id: "nlp_news_scores"
dataset_name: "Transformer-Based News Sentiment Analytics"
category: "Other"
instrument_type: "EQUITY"
region: "USA"
universe: "TOP3000"
delay: 1
field_count: 84
generated_at: "2026-07-23T22:51:21+08:00"
---

# Transformer-Based News Sentiment Analytics (`nlp_news_scores`) data fields

**Category:** Other

This dataset provides daily sentiment scores for global equity news headlines using a custom transformer-based natural language processing model. It covers thousands of securities across major regions and extracts positive, negative, and neutral sentiment from financial news stories, enabling researchers to analyze the impact of news flow on stock prices. By quantifying sentiment and market-moving potential at both story and company levels, the dataset helps identify patterns such as momentum, underreaction, and reversal in price movements. Its structured scores and metadata support robust signal generation, portfolio construction, and predictive modeling, making it a valuable resource for forecasting returns and understanding how news influences market behavior.

## Availability represented by this file

- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`

Every field below was returned by BRAIN for this exact configuration. A field should not be assumed available in other regions, universes, instrument types, or delays unless a corresponding cached file confirms it.

## Dataset metrics

- Fields reported by dataset: 84
- Users: 15
- Alphas generated: 24
- Coverage: 0.9017 (90.17%)
- Value score: 6

## LLM usage guidance

- Use the exact field ID shown in code formatting when generating FASTEXPR.
- Check `Field type` before choosing operators. VECTOR fields normally require a `vec_*` aggregation before scalar time-series or cross-sectional operations.
- Treat adoption and value metrics as research context, not proof of alpha quality.
- Do not use a field outside the configuration documented above without checking another BRAIN response.

## Fields

### `negative_sentiment_average`

Average negative sentiment score.

- Field type: `MATRIX`
- Dataset: `nlp_news_scores` (Transformer-Based News Sentiment Analytics)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 2
- Alphas generated: 2
- Coverage: 0.9017 (90.17%)
- Value score: Not reported

### `negative_sentiment_average_3`

Average negative sentiment score for the stock on that day, aggregated from mapped stories

- Field type: `MATRIX`
- Dataset: `nlp_news_scores` (Transformer-Based News Sentiment Analytics)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9017 (90.17%)
- Value score: Not reported

### `negative_sentiment_average_4`

Average negative sentiment score for this version.

- Field type: `MATRIX`
- Dataset: `nlp_news_scores` (Transformer-Based News Sentiment Analytics)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9017 (90.17%)
- Value score: Not reported

### `negative_sentiment_average_5`

Average negative-story sentiment score for the stock on that day, based on mapped Bloomberg market-moving news stories

- Field type: `MATRIX`
- Dataset: `nlp_news_scores` (Transformer-Based News Sentiment Analytics)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9017 (90.17%)
- Value score: Not reported

### `negative_sentiment_confidence_lower`

Lower bound of confidence interval for negative sentiment score.

- Field type: `MATRIX`
- Dataset: `nlp_news_scores` (Transformer-Based News Sentiment Analytics)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9017 (90.17%)
- Value score: Not reported

### `negative_sentiment_confidence_lower_3`

Lower 95% confidence bound of the daily mean negative sentiment score for the stock (mean ± 1.96 × std/√N)

- Field type: `MATRIX`
- Dataset: `nlp_news_scores` (Transformer-Based News Sentiment Analytics)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9017 (90.17%)
- Value score: Not reported

### `negative_sentiment_confidence_lower_4`

Lower bound of confidence interval for negative sentiment score in this version.

- Field type: `MATRIX`
- Dataset: `nlp_news_scores` (Transformer-Based News Sentiment Analytics)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9017 (90.17%)
- Value score: Not reported

### `negative_sentiment_confidence_lower_5`

Lower 95 percent confidence bound of the negative mean sentiment for the stock on that day (mean minus 1.96 times std divided by sqrt of story count)

- Field type: `MATRIX`
- Dataset: `nlp_news_scores` (Transformer-Based News Sentiment Analytics)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9017 (90.17%)
- Value score: Not reported

### `negative_sentiment_confidence_upper`

Upper bound of confidence interval for negative sentiment score.

- Field type: `MATRIX`
- Dataset: `nlp_news_scores` (Transformer-Based News Sentiment Analytics)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9017 (90.17%)
- Value score: Not reported

### `negative_sentiment_confidence_upper_3`

Upper 95% confidence bound of the daily mean negative sentiment score for the stock (mean ± 1.96 × std/√N)

- Field type: `MATRIX`
- Dataset: `nlp_news_scores` (Transformer-Based News Sentiment Analytics)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9017 (90.17%)
- Value score: Not reported

### `negative_sentiment_confidence_upper_4`

Upper bound of confidence interval for negative sentiment score in this version.

- Field type: `MATRIX`
- Dataset: `nlp_news_scores` (Transformer-Based News Sentiment Analytics)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9017 (90.17%)
- Value score: Not reported

### `negative_sentiment_confidence_upper_5`

Upper 95 percent confidence bound of the negative mean sentiment for the stock on that day (mean plus 1.96 times std divided by sqrt of story count)

- Field type: `MATRIX`
- Dataset: `nlp_news_scores` (Transformer-Based News Sentiment Analytics)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9017 (90.17%)
- Value score: Not reported

### `negative_sentiment_maximum`

Maximum negative sentiment score.

- Field type: `MATRIX`
- Dataset: `nlp_news_scores` (Transformer-Based News Sentiment Analytics)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 2
- Alphas generated: 5
- Coverage: 0.9017 (90.17%)
- Value score: Not reported

### `negative_sentiment_maximum_3`

Maximum negative sentiment score among mapped stories for the stock on that day

- Field type: `MATRIX`
- Dataset: `nlp_news_scores` (Transformer-Based News Sentiment Analytics)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9017 (90.17%)
- Value score: Not reported

### `negative_sentiment_maximum_4`

Maximum negative sentiment score for this version.

- Field type: `MATRIX`
- Dataset: `nlp_news_scores` (Transformer-Based News Sentiment Analytics)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9017 (90.17%)
- Value score: Not reported

### `negative_sentiment_maximum_5`

Maximum observed negative sentiment score among the stock’s mapped news stories on that day

- Field type: `MATRIX`
- Dataset: `nlp_news_scores` (Transformer-Based News Sentiment Analytics)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 2
- Alphas generated: 2
- Coverage: 0.9017 (90.17%)
- Value score: Not reported

### `negative_sentiment_median`

Median negative sentiment score.

- Field type: `MATRIX`
- Dataset: `nlp_news_scores` (Transformer-Based News Sentiment Analytics)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9017 (90.17%)
- Value score: Not reported

### `negative_sentiment_median_3`

Median negative sentiment score for the stock on that day, aggregated from mapped stories

- Field type: `MATRIX`
- Dataset: `nlp_news_scores` (Transformer-Based News Sentiment Analytics)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9017 (90.17%)
- Value score: Not reported

### `negative_sentiment_median_4`

Median negative sentiment score for this version.

- Field type: `MATRIX`
- Dataset: `nlp_news_scores` (Transformer-Based News Sentiment Analytics)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9017 (90.17%)
- Value score: Not reported

### `negative_sentiment_median_5`

Median negative-story sentiment score for the stock on that day, based on mapped Bloomberg market-moving news stories

- Field type: `MATRIX`
- Dataset: `nlp_news_scores` (Transformer-Based News Sentiment Analytics)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9017 (90.17%)
- Value score: Not reported

### `negative_sentiment_minimum`

Minimum negative sentiment score.

- Field type: `MATRIX`
- Dataset: `nlp_news_scores` (Transformer-Based News Sentiment Analytics)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9017 (90.17%)
- Value score: Not reported

### `negative_sentiment_minimum_3`

Minimum negative sentiment score among mapped stories for the stock on that day

- Field type: `MATRIX`
- Dataset: `nlp_news_scores` (Transformer-Based News Sentiment Analytics)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9017 (90.17%)
- Value score: Not reported

### `negative_sentiment_minimum_4`

Minimum negative sentiment score for this version.

- Field type: `MATRIX`
- Dataset: `nlp_news_scores` (Transformer-Based News Sentiment Analytics)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9017 (90.17%)
- Value score: Not reported

### `negative_sentiment_minimum_5`

Minimum observed negative sentiment score among the stock’s mapped news stories on that day

- Field type: `MATRIX`
- Dataset: `nlp_news_scores` (Transformer-Based News Sentiment Analytics)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9017 (90.17%)
- Value score: Not reported

### `negative_sentiment_stddev`

Standard deviation of negative sentiment scores.

- Field type: `MATRIX`
- Dataset: `nlp_news_scores` (Transformer-Based News Sentiment Analytics)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9017 (90.17%)
- Value score: Not reported

### `negative_sentiment_stddev_3`

Standard deviation of negative sentiment scores for the stock on that day

- Field type: `MATRIX`
- Dataset: `nlp_news_scores` (Transformer-Based News Sentiment Analytics)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9017 (90.17%)
- Value score: Not reported

### `negative_sentiment_stddev_4`

Standard deviation of negative sentiment scores for this version.

- Field type: `MATRIX`
- Dataset: `nlp_news_scores` (Transformer-Based News Sentiment Analytics)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9017 (90.17%)
- Value score: Not reported

### `negative_sentiment_stddev_5`

Standard deviation of negative-story sentiment scores for the stock on that day, derived from mapped news stories

- Field type: `MATRIX`
- Dataset: `nlp_news_scores` (Transformer-Based News Sentiment Analytics)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9017 (90.17%)
- Value score: Not reported

### `neutral_sentiment_average`

Average neutral sentiment score.

- Field type: `MATRIX`
- Dataset: `nlp_news_scores` (Transformer-Based News Sentiment Analytics)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9017 (90.17%)
- Value score: Not reported

### `neutral_sentiment_average_3`

Average neutral sentiment score for the stock on that day, aggregated from mapped stories

- Field type: `MATRIX`
- Dataset: `nlp_news_scores` (Transformer-Based News Sentiment Analytics)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9017 (90.17%)
- Value score: Not reported

### `neutral_sentiment_average_4`

Average neutral sentiment score for this version.

- Field type: `MATRIX`
- Dataset: `nlp_news_scores` (Transformer-Based News Sentiment Analytics)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9017 (90.17%)
- Value score: Not reported

### `neutral_sentiment_average_5`

Average neutral-story sentiment score for the stock on that day, based on mapped Bloomberg market-moving news stories

- Field type: `MATRIX`
- Dataset: `nlp_news_scores` (Transformer-Based News Sentiment Analytics)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9017 (90.17%)
- Value score: Not reported

### `neutral_sentiment_confidence_lower`

Lower bound of confidence interval for neutral sentiment score.

- Field type: `MATRIX`
- Dataset: `nlp_news_scores` (Transformer-Based News Sentiment Analytics)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9017 (90.17%)
- Value score: Not reported

### `neutral_sentiment_confidence_lower_3`

Lower 95% confidence bound of the daily mean neutral sentiment score for the stock (mean ± 1.96 × std/√N)

- Field type: `MATRIX`
- Dataset: `nlp_news_scores` (Transformer-Based News Sentiment Analytics)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9017 (90.17%)
- Value score: Not reported

### `neutral_sentiment_confidence_lower_4`

Lower bound of confidence interval for neutral sentiment score in this version.

- Field type: `MATRIX`
- Dataset: `nlp_news_scores` (Transformer-Based News Sentiment Analytics)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9017 (90.17%)
- Value score: Not reported

### `neutral_sentiment_confidence_lower_5`

Lower 95 percent confidence bound of the neutral mean sentiment for the stock on that day (mean minus 1.96 times std divided by sqrt of story count)

- Field type: `MATRIX`
- Dataset: `nlp_news_scores` (Transformer-Based News Sentiment Analytics)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9017 (90.17%)
- Value score: Not reported

### `neutral_sentiment_confidence_upper`

Upper bound of confidence interval for neutral sentiment score.

- Field type: `MATRIX`
- Dataset: `nlp_news_scores` (Transformer-Based News Sentiment Analytics)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9017 (90.17%)
- Value score: Not reported

### `neutral_sentiment_confidence_upper_3`

Upper 95% confidence bound of the daily mean neutral sentiment score for the stock (mean ± 1.96 × std/√N)

- Field type: `MATRIX`
- Dataset: `nlp_news_scores` (Transformer-Based News Sentiment Analytics)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9017 (90.17%)
- Value score: Not reported

### `neutral_sentiment_confidence_upper_4`

Upper bound of confidence interval for neutral sentiment score in this version.

- Field type: `MATRIX`
- Dataset: `nlp_news_scores` (Transformer-Based News Sentiment Analytics)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9017 (90.17%)
- Value score: Not reported

### `neutral_sentiment_confidence_upper_5`

Upper 95 percent confidence bound of the neutral mean sentiment for the stock on that day (mean plus 1.96 times std divided by sqrt of story count)

- Field type: `MATRIX`
- Dataset: `nlp_news_scores` (Transformer-Based News Sentiment Analytics)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9017 (90.17%)
- Value score: Not reported

### `neutral_sentiment_maximum`

Maximum neutral sentiment score.

- Field type: `MATRIX`
- Dataset: `nlp_news_scores` (Transformer-Based News Sentiment Analytics)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9017 (90.17%)
- Value score: Not reported

### `neutral_sentiment_maximum_3`

Maximum neutral sentiment score among mapped stories for the stock on that day

- Field type: `MATRIX`
- Dataset: `nlp_news_scores` (Transformer-Based News Sentiment Analytics)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9017 (90.17%)
- Value score: Not reported

### `neutral_sentiment_maximum_4`

Maximum neutral sentiment score for this version.

- Field type: `MATRIX`
- Dataset: `nlp_news_scores` (Transformer-Based News Sentiment Analytics)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9017 (90.17%)
- Value score: Not reported

### `neutral_sentiment_maximum_5`

Maximum observed neutral sentiment score among the stock’s mapped news stories on that day

- Field type: `MATRIX`
- Dataset: `nlp_news_scores` (Transformer-Based News Sentiment Analytics)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9017 (90.17%)
- Value score: Not reported

### `neutral_sentiment_median`

Median neutral sentiment score.

- Field type: `MATRIX`
- Dataset: `nlp_news_scores` (Transformer-Based News Sentiment Analytics)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9017 (90.17%)
- Value score: Not reported

### `neutral_sentiment_median_3`

Median neutral sentiment score for the stock on that day, aggregated from Bloomberg market‑moving news stories scored by WorldQuant’s model

- Field type: `MATRIX`
- Dataset: `nlp_news_scores` (Transformer-Based News Sentiment Analytics)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9017 (90.17%)
- Value score: Not reported

### `neutral_sentiment_median_4`

Median neutral sentiment score for this version.

- Field type: `MATRIX`
- Dataset: `nlp_news_scores` (Transformer-Based News Sentiment Analytics)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9017 (90.17%)
- Value score: Not reported

### `neutral_sentiment_median_5`

Median neutral-story sentiment score for the stock on that day, based on mapped Bloomberg market-moving news stories

- Field type: `MATRIX`
- Dataset: `nlp_news_scores` (Transformer-Based News Sentiment Analytics)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9017 (90.17%)
- Value score: Not reported

### `neutral_sentiment_minimum`

Minimum neutral sentiment score.

- Field type: `MATRIX`
- Dataset: `nlp_news_scores` (Transformer-Based News Sentiment Analytics)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9017 (90.17%)
- Value score: Not reported

### `neutral_sentiment_minimum_3`

Minimum neutral sentiment score among mapped stories for the stock on that day

- Field type: `MATRIX`
- Dataset: `nlp_news_scores` (Transformer-Based News Sentiment Analytics)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9017 (90.17%)
- Value score: Not reported

### `neutral_sentiment_minimum_4`

Minimum neutral sentiment score for this version.

- Field type: `MATRIX`
- Dataset: `nlp_news_scores` (Transformer-Based News Sentiment Analytics)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9017 (90.17%)
- Value score: Not reported

### `neutral_sentiment_minimum_5`

Minimum observed neutral sentiment score among the stock’s mapped news stories on that day

- Field type: `MATRIX`
- Dataset: `nlp_news_scores` (Transformer-Based News Sentiment Analytics)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9017 (90.17%)
- Value score: Not reported

### `neutral_sentiment_stddev`

Standard deviation of neutral sentiment scores.

- Field type: `MATRIX`
- Dataset: `nlp_news_scores` (Transformer-Based News Sentiment Analytics)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9017 (90.17%)
- Value score: Not reported

### `neutral_sentiment_stddev_3`

Standard deviation of neutral sentiment scores for the stock on that day

- Field type: `MATRIX`
- Dataset: `nlp_news_scores` (Transformer-Based News Sentiment Analytics)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9017 (90.17%)
- Value score: Not reported

### `neutral_sentiment_stddev_4`

Standard deviation of neutral sentiment scores for this version.

- Field type: `MATRIX`
- Dataset: `nlp_news_scores` (Transformer-Based News Sentiment Analytics)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9017 (90.17%)
- Value score: Not reported

### `neutral_sentiment_stddev_5`

Standard deviation of neutral-story sentiment scores for the stock on that day, derived from mapped news stories

- Field type: `MATRIX`
- Dataset: `nlp_news_scores` (Transformer-Based News Sentiment Analytics)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9017 (90.17%)
- Value score: Not reported

### `positive_sentiment_average`

Average positive sentiment score.

- Field type: `MATRIX`
- Dataset: `nlp_news_scores` (Transformer-Based News Sentiment Analytics)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9017 (90.17%)
- Value score: Not reported

### `positive_sentiment_average_3`

Average positive sentiment score for the stock on that day, aggregated from mapped stories

- Field type: `MATRIX`
- Dataset: `nlp_news_scores` (Transformer-Based News Sentiment Analytics)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9017 (90.17%)
- Value score: Not reported

### `positive_sentiment_average_4`

Average positive sentiment score for this version.

- Field type: `MATRIX`
- Dataset: `nlp_news_scores` (Transformer-Based News Sentiment Analytics)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9017 (90.17%)
- Value score: Not reported

### `positive_sentiment_average_5`

Average positive-story sentiment score for the stock on that day, based on mapped Bloomberg market-moving news stories

- Field type: `MATRIX`
- Dataset: `nlp_news_scores` (Transformer-Based News Sentiment Analytics)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9017 (90.17%)
- Value score: Not reported

### `positive_sentiment_confidence_lower`

Lower bound of confidence interval for positive sentiment score.

- Field type: `MATRIX`
- Dataset: `nlp_news_scores` (Transformer-Based News Sentiment Analytics)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9017 (90.17%)
- Value score: Not reported

### `positive_sentiment_confidence_lower_3`

Lower 95% confidence bound of the daily mean positive sentiment score for the stock (mean ± 1.96 × std/√N)

- Field type: `MATRIX`
- Dataset: `nlp_news_scores` (Transformer-Based News Sentiment Analytics)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9017 (90.17%)
- Value score: Not reported

### `positive_sentiment_confidence_lower_4`

Lower bound of confidence interval for positive sentiment score in this version.

- Field type: `MATRIX`
- Dataset: `nlp_news_scores` (Transformer-Based News Sentiment Analytics)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9017 (90.17%)
- Value score: Not reported

### `positive_sentiment_confidence_lower_5`

Lower 95 percent confidence bound of the positive mean sentiment for the stock on that day (mean minus 1.96 times std divided by sqrt of story count)

- Field type: `MATRIX`
- Dataset: `nlp_news_scores` (Transformer-Based News Sentiment Analytics)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9017 (90.17%)
- Value score: Not reported

### `positive_sentiment_confidence_upper`

Upper bound of confidence interval for positive sentiment score.

- Field type: `MATRIX`
- Dataset: `nlp_news_scores` (Transformer-Based News Sentiment Analytics)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9017 (90.17%)
- Value score: Not reported

### `positive_sentiment_confidence_upper_3`

Upper 95% confidence bound of the daily mean positive sentiment score for the stock (mean ± 1.96 × std/√N)

- Field type: `MATRIX`
- Dataset: `nlp_news_scores` (Transformer-Based News Sentiment Analytics)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9017 (90.17%)
- Value score: Not reported

### `positive_sentiment_confidence_upper_4`

Upper bound of confidence interval for positive sentiment score in this version.

- Field type: `MATRIX`
- Dataset: `nlp_news_scores` (Transformer-Based News Sentiment Analytics)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9017 (90.17%)
- Value score: Not reported

### `positive_sentiment_confidence_upper_5`

Upper 95 percent confidence bound of the positive mean sentiment for the stock on that day (mean plus 1.96 times std divided by sqrt of story count)

- Field type: `MATRIX`
- Dataset: `nlp_news_scores` (Transformer-Based News Sentiment Analytics)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9017 (90.17%)
- Value score: Not reported

### `positive_sentiment_maximum`

Maximum positive sentiment score.

- Field type: `MATRIX`
- Dataset: `nlp_news_scores` (Transformer-Based News Sentiment Analytics)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9017 (90.17%)
- Value score: Not reported

### `positive_sentiment_maximum_3`

Maximum positive sentiment score among mapped stories for the stock on that day

- Field type: `MATRIX`
- Dataset: `nlp_news_scores` (Transformer-Based News Sentiment Analytics)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9017 (90.17%)
- Value score: Not reported

### `positive_sentiment_maximum_4`

Maximum positive sentiment score for this version.

- Field type: `MATRIX`
- Dataset: `nlp_news_scores` (Transformer-Based News Sentiment Analytics)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9017 (90.17%)
- Value score: Not reported

### `positive_sentiment_maximum_5`

Maximum observed positive sentiment score among the stock’s mapped news stories on that day

- Field type: `MATRIX`
- Dataset: `nlp_news_scores` (Transformer-Based News Sentiment Analytics)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9017 (90.17%)
- Value score: Not reported

### `positive_sentiment_median`

Median positive sentiment score.

- Field type: `MATRIX`
- Dataset: `nlp_news_scores` (Transformer-Based News Sentiment Analytics)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9017 (90.17%)
- Value score: Not reported

### `positive_sentiment_median_3`

Median positive sentiment score for the stock on that day, aggregated from mapped stories

- Field type: `MATRIX`
- Dataset: `nlp_news_scores` (Transformer-Based News Sentiment Analytics)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9017 (90.17%)
- Value score: Not reported

### `positive_sentiment_median_4`

Median positive sentiment score for this version.

- Field type: `MATRIX`
- Dataset: `nlp_news_scores` (Transformer-Based News Sentiment Analytics)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.9017 (90.17%)
- Value score: Not reported

### `positive_sentiment_median_5`

Median positive-story sentiment score for the stock on that day, based on mapped Bloomberg market-moving news stories

- Field type: `MATRIX`
- Dataset: `nlp_news_scores` (Transformer-Based News Sentiment Analytics)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9017 (90.17%)
- Value score: Not reported

### `positive_sentiment_minimum`

Minimum positive sentiment score.

- Field type: `MATRIX`
- Dataset: `nlp_news_scores` (Transformer-Based News Sentiment Analytics)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9017 (90.17%)
- Value score: Not reported

### `positive_sentiment_minimum_3`

Minimum positive sentiment score among mapped stories for the stock on that day

- Field type: `MATRIX`
- Dataset: `nlp_news_scores` (Transformer-Based News Sentiment Analytics)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9017 (90.17%)
- Value score: Not reported

### `positive_sentiment_minimum_4`

Minimum positive sentiment score for this version.

- Field type: `MATRIX`
- Dataset: `nlp_news_scores` (Transformer-Based News Sentiment Analytics)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9017 (90.17%)
- Value score: Not reported

### `positive_sentiment_minimum_5`

Minimum observed positive sentiment score among the stock’s mapped news stories on that day

- Field type: `MATRIX`
- Dataset: `nlp_news_scores` (Transformer-Based News Sentiment Analytics)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9017 (90.17%)
- Value score: Not reported

### `positive_sentiment_stddev`

Standard deviation of positive sentiment scores.

- Field type: `MATRIX`
- Dataset: `nlp_news_scores` (Transformer-Based News Sentiment Analytics)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9017 (90.17%)
- Value score: Not reported

### `positive_sentiment_stddev_3`

Standard deviation of positive sentiment scores for the stock on that day

- Field type: `MATRIX`
- Dataset: `nlp_news_scores` (Transformer-Based News Sentiment Analytics)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9017 (90.17%)
- Value score: Not reported

### `positive_sentiment_stddev_4`

Standard deviation of positive sentiment scores for this version.

- Field type: `MATRIX`
- Dataset: `nlp_news_scores` (Transformer-Based News Sentiment Analytics)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9017 (90.17%)
- Value score: Not reported

### `positive_sentiment_stddev_5`

Standard deviation of positive-story sentiment scores for the stock on that day, derived from Bloomberg market-moving news mapped to the stock

- Field type: `MATRIX`
- Dataset: `nlp_news_scores` (Transformer-Based News Sentiment Analytics)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.9017 (90.17%)
- Value score: Not reported

## Cache notes

- This file is an account-specific snapshot of the BRAIN API.
- Run the helper with `--force` to refresh changing descriptions and metrics.
