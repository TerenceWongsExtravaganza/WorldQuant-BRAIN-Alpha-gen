---
dataset_id: "news_sentiment_nlp"
dataset_name: "News Sentiment Signal Features"
category: "Other"
instrument_type: "EQUITY"
region: "USA"
universe: "TOP3000"
delay: 1
field_count: 23
generated_at: "2026-07-23T22:55:23+08:00"
---

# News Sentiment Signal Features (`news_sentiment_nlp`) data fields

**Category:** Other

This dataset provides granular sentiment and NLP-derived features extracted from individual news stories and financial articles. It includes metrics such as polarity, readability, subjectivity, and various sentiment scores (positive, negative, fear, certainty, uncertainty, financial up/down, hype, volatility) at both story and entity levels. The data is available at intraday, daily, and hourly intervals, covering thousands of securities across major regions. By quantifying the emotional and informational tone of news in real time, these features can help analysts and models anticipate market reactions, identify sentiment-driven price movements, and enhance alpha generation strategies.

## Availability represented by this file

- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`

Every field below was returned by BRAIN for this exact configuration. A field should not be assumed available in other regions, universes, instrument types, or delays unless a corresponding cached file confirms it.

## Dataset metrics

- Fields reported by dataset: 23
- Users: 2
- Alphas generated: 2
- Coverage: 0.995 (99.50%)
- Value score: 7

## LLM usage guidance

- Use the exact field ID shown in code formatting when generating FASTEXPR.
- Check `Field type` before choosing operators. VECTOR fields normally require a `vec_*` aggregation before scalar time-series or cross-sectional operations.
- Treat adoption and value metrics as research context, not proof of alpha quality.
- Do not use a field outside the configuration documented above without checking another BRAIN response.

## Fields

### `headline_average_sentence_length`

Average number of words per sentence in the headline text.

- Field type: `VECTOR`
- Dataset: `news_sentiment_nlp` (News Sentiment Signal Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.995 (99.50%)
- Value score: Not reported

### `headline_flesch_kincaid_score`

Readability score of the headline based on the Flesch-Kincaid formula.

- Field type: `VECTOR`
- Dataset: `news_sentiment_nlp` (News Sentiment Signal Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.995 (99.50%)
- Value score: Not reported

### `headline_flesch_readability_score`

Readability score of the headline based on the Flesch formula.

- Field type: `VECTOR`
- Dataset: `news_sentiment_nlp` (News Sentiment Signal Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.995 (99.50%)
- Value score: Not reported

### `headline_gunning_fog_index`

Readability index of the headline based on the Gunning Fog formula.

- Field type: `VECTOR`
- Dataset: `news_sentiment_nlp` (News Sentiment Signal Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.995 (99.50%)
- Value score: Not reported

### `headline_sentence_sentiment_average`

Average sentiment score across all sentences in the headline.

- Field type: `VECTOR`
- Dataset: `news_sentiment_nlp` (News Sentiment Signal Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.995 (99.50%)
- Value score: Not reported

### `headline_sentence_sentiment_maximum`

Maximum sentiment score among all sentences in the headline.

- Field type: `VECTOR`
- Dataset: `news_sentiment_nlp` (News Sentiment Signal Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.995 (99.50%)
- Value score: Not reported

### `headline_sentence_sentiment_median`

Median sentiment score across all sentences in the headline.

- Field type: `VECTOR`
- Dataset: `news_sentiment_nlp` (News Sentiment Signal Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.995 (99.50%)
- Value score: Not reported

### `headline_sentence_sentiment_minimum`

Minimum sentiment score among all sentences in the headline.

- Field type: `VECTOR`
- Dataset: `news_sentiment_nlp` (News Sentiment Signal Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.995 (99.50%)
- Value score: Not reported

### `headline_sentence_sentiment_variance`

Variance of sentiment scores across all sentences in the headline.

- Field type: `VECTOR`
- Dataset: `news_sentiment_nlp` (News Sentiment Signal Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.995 (99.50%)
- Value score: Not reported

### `headline_sentiment_vader_score`

Overall sentiment score of the headline using the VADER model.

- Field type: `VECTOR`
- Dataset: `news_sentiment_nlp` (News Sentiment Signal Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.995 (99.50%)
- Value score: Not reported

### `headline_sentiwordnet_negative_polarity`

Negative polarity score of the headline text from SentiWordNet.

- Field type: `VECTOR`
- Dataset: `news_sentiment_nlp` (News Sentiment Signal Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.995 (99.50%)
- Value score: Not reported

### `headline_sentiwordnet_neutral_polarity`

Neutral polarity score of the headline text from SentiWordNet.

- Field type: `VECTOR`
- Dataset: `news_sentiment_nlp` (News Sentiment Signal Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.995 (99.50%)
- Value score: Not reported

### `headline_sentiwordnet_positive_polarity`

Positive polarity score of the headline text from SentiWordNet.

- Field type: `VECTOR`
- Dataset: `news_sentiment_nlp` (News Sentiment Signal Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 2
- Alphas generated: 2
- Coverage: 0.995 (99.50%)
- Value score: Not reported

### `headline_smog_readability_index`

Readability index of the headline based on the SMOG formula.

- Field type: `VECTOR`
- Dataset: `news_sentiment_nlp` (News Sentiment Signal Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.995 (99.50%)
- Value score: Not reported

### `headline_stopword_frequency`

Frequency of stop words found in the headline text.

- Field type: `VECTOR`
- Dataset: `news_sentiment_nlp` (News Sentiment Signal Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.995 (99.50%)
- Value score: Not reported

### `headline_subjectivity_score`

Degree of subjectivity expressed in the headline text.

- Field type: `VECTOR`
- Dataset: `news_sentiment_nlp` (News Sentiment Signal Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.995 (99.50%)
- Value score: Not reported

### `headline_textblob_sentiment_score`

Overall sentiment score of the headline using the TextBlob model.

- Field type: `VECTOR`
- Dataset: `news_sentiment_nlp` (News Sentiment Signal Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.995 (99.50%)
- Value score: Not reported

### `headline_total_sentence_count`

Number of sentences present in the headline text.

- Field type: `VECTOR`
- Dataset: `news_sentiment_nlp` (News Sentiment Signal Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.995 (99.50%)
- Value score: Not reported

### `headline_unique_word_count`

Number of unique words present in the headline text.

- Field type: `VECTOR`
- Dataset: `news_sentiment_nlp` (News Sentiment Signal Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.995 (99.50%)
- Value score: Not reported

### `headline_vader_negative_polarity`

Negative polarity score of the headline text using the VADER model.

- Field type: `VECTOR`
- Dataset: `news_sentiment_nlp` (News Sentiment Signal Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.995 (99.50%)
- Value score: Not reported

### `headline_vader_neutral_polarity`

Neutral polarity score of the headline text using the VADER model.

- Field type: `VECTOR`
- Dataset: `news_sentiment_nlp` (News Sentiment Signal Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.995 (99.50%)
- Value score: Not reported

### `headline_vader_positive_polarity`

Positive polarity score of the headline text using the VADER model.

- Field type: `VECTOR`
- Dataset: `news_sentiment_nlp` (News Sentiment Signal Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.995 (99.50%)
- Value score: Not reported

### `headline_word_count_total`

Total number of words in the headline text.

- Field type: `VECTOR`
- Dataset: `news_sentiment_nlp` (News Sentiment Signal Features)
- Category: Other
- Instrument type: `EQUITY`
- Region: `USA`
- Universe: `TOP3000`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.995 (99.50%)
- Value score: Not reported

## Cache notes

- This file is an account-specific snapshot of the BRAIN API.
- Run the helper with `--force` to refresh changing descriptions and metrics.
