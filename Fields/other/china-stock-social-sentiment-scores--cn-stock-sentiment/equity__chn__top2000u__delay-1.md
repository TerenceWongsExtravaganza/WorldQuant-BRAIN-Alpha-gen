---
dataset_id: "cn_stock_sentiment"
dataset_name: "China Stock Social Sentiment Scores"
category: "Other"
instrument_type: "EQUITY"
region: "CHN"
universe: "TOP2000U"
delay: 1
field_count: 49
generated_at: "2026-12-25T12:21:03+08:00"
---

# China Stock Social Sentiment Scores (`cn_stock_sentiment`) data fields

**Category:** Other

This dataset provides quantified sentiment scores derived from social media posts and comments related to stocks listed on the Shanghai and Shenzhen Stock Exchanges. Using an AI-driven model, it analyzes the emotional tone—bullish, bearish, or neutral—expressed by investors and key opinion leaders across various platforms. The data includes metrics such as the number of likes, comments, shares, and sentiment probabilities, along with industry and company mentions. By aggregating and tracking sentiment trends, this dataset offers valuable insights into market mood and investor behavior, which can be leveraged to anticipate price movements and inform trading strategies.

## Availability represented by this file

- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`

Every field below was returned by BRAIN for this exact configuration. A field should not be assumed available in other regions, universes, instrument types, or delays unless a corresponding cached file confirms it.

## Dataset metrics

- Fields reported by dataset: 49
- Users: 333
- Alphas generated: 800
- Coverage: 0.7101 (71.01%)
- Value score: 3

## LLM usage guidance

- Use the exact field ID shown in code formatting when generating FASTEXPR.
- Check `Field type` before choosing operators. VECTOR fields normally require a `vec_*` aggregation before scalar time-series or cross-sectional operations.
- Treat adoption and value metrics as research context, not proof of alpha quality.
- Do not use a field outside the configuration documented above without checking another BRAIN response.

## Fields

### `bearish_sentiment_probability`

Probability that the comment expresses a short or negative sentiment (range 0 to 1)

- Field type: `VECTOR`
- Dataset: `cn_stock_sentiment` (China Stock Social Sentiment Scores)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 133
- Alphas generated: 303
- Coverage: 0.7108 (71.08%)
- Value score: Not reported
- Underutilized: yes

### `bearish_sentiment_probability_2`

Probability that the post expresses bearish/short sentiment

- Field type: `VECTOR`
- Dataset: `cn_stock_sentiment` (China Stock Social Sentiment Scores)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 85
- Alphas generated: 183
- Coverage: 0.7095 (70.95%)
- Value score: Not reported
- Underutilized: yes

### `bullish_sentiment_probability`

Probability that the comment expresses a long or positive sentiment (range 0 to 1)

- Field type: `VECTOR`
- Dataset: `cn_stock_sentiment` (China Stock Social Sentiment Scores)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 182
- Alphas generated: 470
- Coverage: 0.7108 (71.08%)
- Value score: Not reported
- Underutilized: yes

### `bullish_sentiment_probability_2`

Probability the post expresses a long/positive sentiment

- Field type: `VECTOR`
- Dataset: `cn_stock_sentiment` (China Stock Social Sentiment Scores)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 83
- Alphas generated: 160
- Coverage: 0.7095 (70.95%)
- Value score: Not reported
- Underutilized: yes

### `chinese_word_total`

Count of Chinese characters in the comment text

- Field type: `VECTOR`
- Dataset: `cn_stock_sentiment` (China Stock Social Sentiment Scores)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 66
- Alphas generated: 102
- Coverage: 0.7108 (71.08%)
- Value score: Not reported
- Underutilized: yes

### `chinese_word_total_2`

Count of Chinese characters in the post content

- Field type: `VECTOR`
- Dataset: `cn_stock_sentiment` (China Stock Social Sentiment Scores)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 35
- Alphas generated: 50
- Coverage: 0.7095 (70.95%)
- Value score: Not reported
- Underutilized: yes

### `effective_word_total`

Number of tokens in the comment after removing emoticons

- Field type: `VECTOR`
- Dataset: `cn_stock_sentiment` (China Stock Social Sentiment Scores)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 47
- Alphas generated: 69
- Coverage: 0.7108 (71.08%)
- Value score: Not reported
- Underutilized: yes

### `effective_word_total_2`

Number of effective tokens after removing emoticons

- Field type: `VECTOR`
- Dataset: `cn_stock_sentiment` (China Stock Social Sentiment Scores)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 26
- Alphas generated: 34
- Coverage: 0.7095 (70.95%)
- Value score: Not reported
- Underutilized: yes

### `headline_body_relation_type`

Whether title is part of body: 0=title not in body, 1=title included; affects TotalWordCount

- Field type: `VECTOR`
- Dataset: `cn_stock_sentiment` (China Stock Social Sentiment Scores)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 25
- Alphas generated: 48
- Coverage: 0.7095 (70.95%)
- Value score: Not reported
- Underutilized: yes

### `headline_word_count`

Number of tokens in the title

- Field type: `VECTOR`
- Dataset: `cn_stock_sentiment` (China Stock Social Sentiment Scores)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 34
- Alphas generated: 66
- Coverage: 0.7095 (70.95%)
- Value score: Not reported
- Underutilized: yes

### `industry_classification_level2`

Matched SWS industry level2 list (A for direct mapping, B for mentioning its sub industry)

- Field type: `VECTOR`
- Dataset: `cn_stock_sentiment` (China Stock Social Sentiment Scores)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 18
- Alphas generated: 30
- Coverage: 0.7108 (71.08%)
- Value score: Not reported
- Underutilized: yes

### `industry_classification_level2_2`

Matched SWS industry level2 list (A for direct mapping, B for mentioning its sub industry)

- Field type: `VECTOR`
- Dataset: `cn_stock_sentiment` (China Stock Social Sentiment Scores)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 15
- Alphas generated: 17
- Coverage: 0.7095 (70.95%)
- Value score: Not reported
- Underutilized: yes

### `industry_term_quantity`

Mentioned industry raw information word count

- Field type: `VECTOR`
- Dataset: `cn_stock_sentiment` (China Stock Social Sentiment Scores)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 38
- Alphas generated: 52
- Coverage: 0.7108 (71.08%)
- Value score: Not reported
- Underutilized: yes

### `industry_term_quantity_2`

Count of raw industry mentions extracted from the text

- Field type: `VECTOR`
- Dataset: `cn_stock_sentiment` (China Stock Social Sentiment Scores)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 23
- Alphas generated: 28
- Coverage: 0.7095 (70.95%)
- Value score: Not reported
- Underutilized: yes

### `industry_terms_list`

Mentioned industry raw information

- Field type: `VECTOR`
- Dataset: `cn_stock_sentiment` (China Stock Social Sentiment Scores)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 19
- Alphas generated: 20
- Coverage: 0.7108 (71.08%)
- Value score: Not reported
- Underutilized: yes

### `industry_terms_list_2`

Raw industry names or phrases mentioned in the post

- Field type: `VECTOR`
- Dataset: `cn_stock_sentiment` (China Stock Social Sentiment Scores)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 9
- Alphas generated: 9
- Coverage: 0.7095 (70.95%)
- Value score: Not reported
- Underutilized: yes

### `irrelevant_sentiment_probability`

Probability that the comment is irrelevant to sentiment (range 0 to 1)

- Field type: `VECTOR`
- Dataset: `cn_stock_sentiment` (China Stock Social Sentiment Scores)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 37
- Alphas generated: 53
- Coverage: 0.7108 (71.08%)
- Value score: Not reported
- Underutilized: yes

### `irrelevant_sentiment_probability_2`

Probability that the post is irrelevant

- Field type: `VECTOR`
- Dataset: `cn_stock_sentiment` (China Stock Social Sentiment Scores)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 37
- Alphas generated: 50
- Coverage: 0.7095 (70.95%)
- Value score: Not reported
- Underutilized: yes

### `main_text_word_count`

Total number of tokens in the comment body

- Field type: `VECTOR`
- Dataset: `cn_stock_sentiment` (China Stock Social Sentiment Scores)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 45
- Alphas generated: 83
- Coverage: 0.7108 (71.08%)
- Value score: Not reported
- Underutilized: yes

### `main_text_word_count_2`

Number of tokens in the body content

- Field type: `VECTOR`
- Dataset: `cn_stock_sentiment` (China Stock Social Sentiment Scores)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 18
- Alphas generated: 20
- Coverage: 0.7095 (70.95%)
- Value score: Not reported
- Underutilized: yes

### `mentioned_stock_names`

List of A-share company names mentioned in the comment

- Field type: `VECTOR`
- Dataset: `cn_stock_sentiment` (China Stock Social Sentiment Scores)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 23
- Alphas generated: 0
- Coverage: 0.7108 (71.08%)
- Value score: Not reported
- Underutilized: yes

### `mentioned_stock_names_2`

List of mentioned A-share company names

- Field type: `VECTOR`
- Dataset: `cn_stock_sentiment` (China Stock Social Sentiment Scores)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 15
- Alphas generated: 19
- Coverage: 0.7095 (70.95%)
- Value score: Not reported
- Underutilized: yes

### `negative_emoji_count`

Count of negative emoticons in the comment

- Field type: `VECTOR`
- Dataset: `cn_stock_sentiment` (China Stock Social Sentiment Scores)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 58
- Alphas generated: 85
- Coverage: 0.7108 (71.08%)
- Value score: Not reported
- Underutilized: yes

### `negative_emoji_count_2`

Count of negative emoticons in the content

- Field type: `VECTOR`
- Dataset: `cn_stock_sentiment` (China Stock Social Sentiment Scores)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 31
- Alphas generated: 66
- Coverage: 0.7095 (70.95%)
- Value score: Not reported
- Underutilized: yes

### `neutral_emoji_quantity`

Count of neutral emoticons in the comment

- Field type: `VECTOR`
- Dataset: `cn_stock_sentiment` (China Stock Social Sentiment Scores)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 29
- Alphas generated: 40
- Coverage: 0.7108 (71.08%)
- Value score: Not reported
- Underutilized: yes

### `neutral_emoji_quantity_2`

Count of neutral emoticons in the content

- Field type: `VECTOR`
- Dataset: `cn_stock_sentiment` (China Stock Social Sentiment Scores)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 18
- Alphas generated: 19
- Coverage: 0.7095 (70.95%)
- Value score: Not reported
- Underutilized: yes

### `neutral_sentiment_probability`

Model-estimated probability that the comment is neutral

- Field type: `VECTOR`
- Dataset: `cn_stock_sentiment` (China Stock Social Sentiment Scores)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 43
- Alphas generated: 97
- Coverage: 0.7108 (71.08%)
- Value score: Not reported
- Underutilized: yes

### `neutral_sentiment_probability_2`

Probability the post is neutral

- Field type: `VECTOR`
- Dataset: `cn_stock_sentiment` (China Stock Social Sentiment Scores)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 39
- Alphas generated: 68
- Coverage: 0.7095 (70.95%)
- Value score: Not reported
- Underutilized: yes

### `non_chinese_word_count`

Count of non-Chinese, non-punctuation characters such as digits, Latin letters, and symbols

- Field type: `VECTOR`
- Dataset: `cn_stock_sentiment` (China Stock Social Sentiment Scores)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 28
- Alphas generated: 52
- Coverage: 0.7108 (71.08%)
- Value score: Not reported
- Underutilized: yes

### `non_chinese_word_count_2`

Count of non-Chinese, non-punctuation characters (numbers, letters, symbols) in the content

- Field type: `VECTOR`
- Dataset: `cn_stock_sentiment` (China Stock Social Sentiment Scores)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 25
- Alphas generated: 38
- Coverage: 0.7095 (70.95%)
- Value score: Not reported
- Underutilized: yes

### `other_company_names_mentioned`

List of non–A-share company names mentioned (unlisted or overseas-listed)

- Field type: `VECTOR`
- Dataset: `cn_stock_sentiment` (China Stock Social Sentiment Scores)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 16
- Alphas generated: 0
- Coverage: 0.7108 (71.08%)
- Value score: Not reported
- Underutilized: yes

### `other_company_names_mentioned_2`

Mentioned Non A share stock name list (unlisted or listed oversea)

- Field type: `VECTOR`
- Dataset: `cn_stock_sentiment` (China Stock Social Sentiment Scores)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 10
- Alphas generated: 0
- Coverage: 0.7095 (70.95%)
- Value score: Not reported
- Underutilized: yes

### `overall_word_count`

Total tokens: if TitleValueType=0, equals BodyWordCount; if 1, equals BodyWordCount+TitleWordCount

- Field type: `VECTOR`
- Dataset: `cn_stock_sentiment` (China Stock Social Sentiment Scores)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 25
- Alphas generated: 37
- Coverage: 0.7095 (70.95%)
- Value score: Not reported
- Underutilized: yes

### `positive_emoji_quantity`

Number of positive emoticons in the comment content

- Field type: `VECTOR`
- Dataset: `cn_stock_sentiment` (China Stock Social Sentiment Scores)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 49
- Alphas generated: 65
- Coverage: 0.7108 (71.08%)
- Value score: Not reported
- Underutilized: yes

### `positive_emoji_quantity_2`

Count of positive emoticons in the content

- Field type: `VECTOR`
- Dataset: `cn_stock_sentiment` (China Stock Social Sentiment Scores)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 27
- Alphas generated: 43
- Coverage: 0.7095 (70.95%)
- Value score: Not reported
- Underutilized: yes

### `punctuation_mark_count`

Count of punctuation characters and spaces in the comment

- Field type: `VECTOR`
- Dataset: `cn_stock_sentiment` (China Stock Social Sentiment Scores)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 22
- Alphas generated: 29
- Coverage: 0.7108 (71.08%)
- Value score: Not reported
- Underutilized: yes

### `punctuation_mark_count_2`

Count of punctuation marks and spaces

- Field type: `VECTOR`
- Dataset: `cn_stock_sentiment` (China Stock Social Sentiment Scores)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 16
- Alphas generated: 17
- Coverage: 0.7095 (70.95%)
- Value score: Not reported
- Underutilized: yes

### `qa_session_indicator`

Flag for director/secretary Q&A post: 0=no, 1=yes

- Field type: `VECTOR`
- Dataset: `cn_stock_sentiment` (China Stock Social Sentiment Scores)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 157
- Alphas generated: 291
- Coverage: 0.7095 (70.95%)
- Value score: Not reported
- Underutilized: yes

### `redistribution_status_tag`

Flag indicating redistributed content (e.g., Q&A, exchange message, news, broker report, company announcement): 0=no, 1=yes

- Field type: `VECTOR`
- Dataset: `cn_stock_sentiment` (China Stock Social Sentiment Scores)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 38
- Alphas generated: 61
- Coverage: 0.7095 (70.95%)
- Value score: Not reported
- Underutilized: yes

### `referenced_stock_codes`

List of A-share stock codes mentioned in the comment

- Field type: `VECTOR`
- Dataset: `cn_stock_sentiment` (China Stock Social Sentiment Scores)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 15
- Alphas generated: 17
- Coverage: 0.7108 (71.08%)
- Value score: Not reported
- Underutilized: yes

### `referenced_stock_codes_2`

List of mentioned China A-share stock codes in the post

- Field type: `VECTOR`
- Dataset: `cn_stock_sentiment` (China Stock Social Sentiment Scores)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 12
- Alphas generated: 15
- Coverage: 0.7095 (70.95%)
- Value score: Not reported
- Underutilized: yes

### `sentence_total_count`

Number of sentences in the comment body

- Field type: `VECTOR`
- Dataset: `cn_stock_sentiment` (China Stock Social Sentiment Scores)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 37
- Alphas generated: 50
- Coverage: 0.7108 (71.08%)
- Value score: Not reported
- Underutilized: yes

### `sentence_total_count_2`

Number of sentences in the body

- Field type: `VECTOR`
- Dataset: `cn_stock_sentiment` (China Stock Social Sentiment Scores)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 30
- Alphas generated: 46
- Coverage: 0.7095 (70.95%)
- Value score: Not reported
- Underutilized: yes

### `sentiment_numeric_label`

Discrete sentiment class for the comment: 1 long, 0 neutral or irrelevant, -1 short

- Field type: `VECTOR`
- Dataset: `cn_stock_sentiment` (China Stock Social Sentiment Scores)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 66
- Alphas generated: 134
- Coverage: 0.7108 (71.08%)
- Value score: Not reported
- Underutilized: yes

### `sentiment_numeric_label_2`

Multi-class sentiment label for the post: 1=long/bullish, 0=neutral or irrelevant, -1=short/bearish

- Field type: `VECTOR`
- Dataset: `cn_stock_sentiment` (China Stock Social Sentiment Scores)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 35
- Alphas generated: 73
- Coverage: 0.7095 (70.95%)
- Value score: Not reported
- Underutilized: yes

### `stock_mention_count`

Number of A-share companies mentioned in the comment

- Field type: `VECTOR`
- Dataset: `cn_stock_sentiment` (China Stock Social Sentiment Scores)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 41
- Alphas generated: 67
- Coverage: 0.7108 (71.08%)
- Value score: Not reported
- Underutilized: yes

### `stock_mention_count_2`

Number of A-share companies mentioned in the post

- Field type: `VECTOR`
- Dataset: `cn_stock_sentiment` (China Stock Social Sentiment Scores)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 25
- Alphas generated: 32
- Coverage: 0.7095 (70.95%)
- Value score: Not reported
- Underutilized: yes

### `total_emoji_count`

Total number of emoticons in the comment content

- Field type: `VECTOR`
- Dataset: `cn_stock_sentiment` (China Stock Social Sentiment Scores)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 36
- Alphas generated: 53
- Coverage: 0.7108 (71.08%)
- Value score: Not reported
- Underutilized: yes

### `total_emoji_count_2`

Total number of emoticons in the content

- Field type: `VECTOR`
- Dataset: `cn_stock_sentiment` (China Stock Social Sentiment Scores)
- Category: Other
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 27
- Alphas generated: 35
- Coverage: 0.7095 (70.95%)
- Value score: Not reported
- Underutilized: yes

## Cache notes

- This file is an account-specific snapshot of the BRAIN API.
- Run the helper with `--force` to refresh changing descriptions and metrics.
