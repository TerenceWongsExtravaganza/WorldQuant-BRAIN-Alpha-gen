---
dataset_id: "market_news_sent"
dataset_name: "Financial Market News Sentiment"
category: "Other"
instrument_type: "EQUITY"
region: "CHN"
universe: "TOP2000U"
delay: 1
field_count: 3
generated_at: "2026-12-25T12:20:10+08:00"
---

# Financial Market News Sentiment (`market_news_sent`) data fields

**Category:** Other

This dataset aggregates and processes news articles from over 200 finance, economics, industry, and government sources, including social media and official company accounts. It provides detailed metadata for each news item, such as publication time, source, and relevance to specific companies, along with sentiment analysis and relevance scoring. The data is deduplicated, classified, and tagged with industry and event types, enabling users to track news flow, sentiment trends, and rumor responses at the company and sector level. By quantifying news sentiment and relevance, the dataset offers valuable signals for predicting short-term price movements and market reactions, supporting both quantitative and qualitative investment strategies.

## Availability represented by this file

- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`

Every field below was returned by BRAIN for this exact configuration. A field should not be assumed available in other regions, universes, instrument types, or delays unless a corresponding cached file confirms it.

## Dataset metrics

- Fields reported by dataset: 3
- Users: 17
- Alphas generated: 33
- Coverage: 0.9974 (99.74%)
- Value score: 6

## LLM usage guidance

- Use the exact field ID shown in code formatting when generating FASTEXPR.
- Check `Field type` before choosing operators. VECTOR fields normally require a `vec_*` aggregation before scalar time-series or cross-sectional operations.
- Treat adoption and value metrics as research context, not proof of alpha quality.
- Do not use a field outside the configuration documented above without checking another BRAIN response.

## Fields

### `company_news_popularity_score`

Daily news attention index for the company, computed by smoothing company and market historical popularity and normalizing across all companies

- Field type: `VECTOR`
- Dataset: `market_news_sent` (Financial Market News Sentiment)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 26
- Alphas generated: 0
- Coverage: 0.9974 (99.74%)
- Value score: Not reported
- Underutilized: yes

### `company_news_sentiment_metric`

Daily company sentiment index incorporating related news relevance and sentiment factors

- Field type: `VECTOR`
- Dataset: `market_news_sent` (Financial Market News Sentiment)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 41
- Alphas generated: 74
- Coverage: 0.9974 (99.74%)
- Value score: Not reported
- Underutilized: yes

### `deduplicated_news_item_count`

It's not the number of news related to each company, but the total number of news that is effective after filtering the duplicate on the same day.

- Field type: `VECTOR`
- Dataset: `market_news_sent` (Financial Market News Sentiment)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 6
- Alphas generated: 6
- Coverage: 0.9974 (99.74%)
- Value score: Not reported
- Underutilized: yes

## Cache notes

- This file is an account-specific snapshot of the BRAIN API.
- Run the helper with `--force` to refresh changing descriptions and metrics.
