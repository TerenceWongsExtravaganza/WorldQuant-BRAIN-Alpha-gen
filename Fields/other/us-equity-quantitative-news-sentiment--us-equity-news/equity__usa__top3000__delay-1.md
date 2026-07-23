---
dataset_id: "us_equity_news"
dataset_name: "US Equity Quantitative News Sentiment"
category: "Other"
instrument_type: "EQUITY"
region: "USA"
universe: "TOP3000"
delay: 1
field_count: 8
generated_at: "2026-07-23T22:50:45+08:00"
---

# US Equity Quantitative News Sentiment (`us_equity_news`) data fields

**Category:** Other

This dataset provides a comprehensive quantitative analysis of news articles related to U.S. equities, capturing sentiment metrics such as average, high, and low sentiment scores, as well as counts of positive and negative words. Each article is tagged with relevant company identifiers, ticker symbols, and topic classifications, allowing for precise mapping of news impact to specific securities. The dataset includes measures of article relevance, impact scores, and quintile rankings based on sentiment, enabling users to identify companies experiencing significant positive or negative news coverage. By tracking sentiment trends and their monotonic correlation with subsequent price movements, the dataset offers proven signals that can be leveraged for short-term and longer-term trading strategies, making it a valuable resource for predicting price shifts driven by news events.

## Availability represented by this file

- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`

Every field below was returned by BRAIN for this exact configuration. A field should not be assumed available in other regions, universes, instrument types, or delays unless a corresponding cached file confirms it.

## Dataset metrics

- Fields reported by dataset: 8
- Users: 13
- Alphas generated: 30
- Coverage: 0.9627 (96.27%)
- Value score: 5

## LLM usage guidance

- Use the exact field ID shown in code formatting when generating FASTEXPR.
- Check `Field type` before choosing operators. VECTOR fields normally require a `vec_*` aggregation before scalar time-series or cross-sectional operations.
- Treat adoption and value metrics as research context, not proof of alpha quality.
- Do not use a field outside the configuration documented above without checking another BRAIN response.

## Fields

### `count_negative_phrases`

Number of negative words or phrases in the article.

- Field type: `VECTOR`
- Dataset: `us_equity_news` (US Equity Quantitative News Sentiment)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 4
- Alphas generated: 6
- Coverage: 0.9627 (96.27%)
- Value score: Not reported

### `count_positive_phrases`

Number of positive words or phrases in the article.

- Field type: `VECTOR`
- Dataset: `us_equity_news` (US Equity Quantitative News Sentiment)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 5
- Alphas generated: 8
- Coverage: 0.9627 (96.27%)
- Value score: Not reported

### `maximum_sentiment_score`

Highest sentiment score found within the article.

- Field type: `VECTOR`
- Dataset: `us_equity_news` (US Equity Quantitative News Sentiment)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 4
- Alphas generated: 5
- Coverage: 0.9627 (96.27%)
- Value score: Not reported

### `mean_sentiment_score_article`

Average sentiment score calculated for the article.

- Field type: `VECTOR`
- Dataset: `us_equity_news` (US Equity Quantitative News Sentiment)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 2
- Alphas generated: 2
- Coverage: 0.9627 (96.27%)
- Value score: Not reported

### `minimum_sentiment_score`

Lowest sentiment score found within the article.

- Field type: `VECTOR`
- Dataset: `us_equity_news` (US Equity Quantitative News Sentiment)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 2
- Alphas generated: 3
- Coverage: 0.9627 (96.27%)
- Value score: Not reported

### `security_relevance_percentage`

Percentage indicating how relevant the article is to the referenced security.

- Field type: `VECTOR`
- Dataset: `us_equity_news` (US Equity Quantitative News Sentiment)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 2
- Alphas generated: 2
- Coverage: 0.9627 (96.27%)
- Value score: Not reported

### `sentiment_tagged_phrase_count`

Number of words or phrases tagged with sentiment in the article.

- Field type: `VECTOR`
- Dataset: `us_equity_news` (US Equity Quantitative News Sentiment)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 2
- Alphas generated: 2
- Coverage: 0.9627 (96.27%)
- Value score: Not reported

### `total_word_count_article`

Total number of words in the article.

- Field type: `VECTOR`
- Dataset: `us_equity_news` (US Equity Quantitative News Sentiment)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 8
- Coverage: 0.9627 (96.27%)
- Value score: Not reported

## Cache notes

- This file is an account-specific snapshot of the BRAIN API.
- Run the helper with `--force` to refresh changing descriptions and metrics.
