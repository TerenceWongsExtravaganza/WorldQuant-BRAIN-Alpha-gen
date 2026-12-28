---
dataset_id: "model26"
dataset_name: "Analyst Revisions"
category: "Model"
instrument_type: "EQUITY"
region: "CHN"
universe: "TOP2000U"
delay: 1
field_count: 126
generated_at: "2026-12-25T12:22:44+08:00"
---

# Analyst Revisions (`model26`) data fields

**Category:** Model

This dataset provides a comprehensive mapping between Bloomberg IDs (BBIDs) and Reuters Instrument Codes (RICs), facilitating cross-platform security identification and integration. It is essential for linking and harmonizing data from Bloomberg and Reuters sources, enabling seamless data aggregation, analysis, and reconciliation across different financial systems. While not directly predictive of price movements, accurate identifier mapping is crucial for ensuring data integrity in multi-source quantitative research, portfolio management, and trading operations.

## Availability represented by this file

- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`

Every field below was returned by BRAIN for this exact configuration. A field should not be assumed available in other regions, universes, instrument types, or delays unless a corresponding cached file confirms it.

## Dataset metrics

- Fields reported by dataset: 126
- Users: 846
- Alphas generated: 3,034
- Coverage: 0.6293 (62.93%)
- Value score: 2

## LLM usage guidance

- Use the exact field ID shown in code formatting when generating FASTEXPR.
- Check `Field type` before choosing operators. VECTOR fields normally require a `vec_*` aggregation before scalar time-series or cross-sectional operations.
- Treat adoption and value metrics as research context, not proof of alpha quality.
- Do not use a field outside the configuration documented above without checking another BRAIN response.

## Fields

### `mdl26_5yr_hstrcl_grwth_rt`

5year historical growth rate

- Field type: `MATRIX`
- Dataset: `model26` (Analyst Revisions)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 11
- Alphas generated: 13
- Coverage: 0.5028 (50.28%)
- Value score: Not reported
- Underutilized: no

### `mdl26_7dy_bld_stmt_flg_fq1_rnngs`

Flag indicating a bold FQ1 earnings estimate occurred within the past 7 days

- Field type: `MATRIX`
- Dataset: `model26` (Analyst Revisions)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 38
- Alphas generated: 53
- Coverage: 0.612 (61.20%)
- Value score: Not reported
- Underutilized: yes

### `mdl26_actual_last_q_earnings`

Actual earnings reported for the most recent fiscal quarter

- Field type: `MATRIX`
- Dataset: `model26` (Analyst Revisions)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 3
- Alphas generated: 3
- Coverage: 0.3159 (31.59%)
- Value score: Not reported
- Underutilized: yes

### `mdl26_actual_last_y_earnings`

Actual earnings reported for the most recent fiscal year

- Field type: `MATRIX`
- Dataset: `model26` (Analyst Revisions)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 16
- Alphas generated: 24
- Coverage: 0.6064 (60.64%)
- Value score: Not reported
- Underutilized: yes

### `mdl26_arm_new_activity_flag`

Flag indicating newly detected analyst activity or revisions impacting ARM on this date; 1 = new activity present, 0 = none

- Field type: `MATRIX`
- Dataset: `model26` (Analyst Revisions)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 17
- Alphas generated: 22
- Coverage: 0.5802 (58.02%)
- Value score: Not reported
- Underutilized: yes

### `mdl26_bld_stmt_flg_fq1_rnngs`

Flag indicating whether the current fiscal quarter 1 earnings estimate is bold (significantly different from consensus)

- Field type: `MATRIX`
- Dataset: `model26` (Analyst Revisions)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 32
- Alphas generated: 38
- Coverage: 0.6113 (61.13%)
- Value score: Not reported
- Underutilized: yes

### `mdl26_blndd_grwth_ndstry_prcntl`

blended growth industry percentile

- Field type: `MATRIX`
- Dataset: `model26` (Analyst Revisions)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 9
- Alphas generated: 10
- Coverage: 0.6335 (63.35%)
- Value score: Not reported
- Underutilized: yes

### `mdl26_blndd_grwth_rt_smrtstmt`

blended growth rate smartestimate

- Field type: `MATRIX`
- Dataset: `model26` (Analyst Revisions)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 19
- Alphas generated: 25
- Coverage: 0.6342 (63.42%)
- Value score: Not reported
- Underutilized: yes

### `mdl26_blndd_grwth_sctr_prcntl`

blended growth sector percentile

- Field type: `MATRIX`
- Dataset: `model26` (Analyst Revisions)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 12
- Alphas generated: 18
- Coverage: 0.6335 (63.35%)
- Value score: Not reported
- Underutilized: no

### `mdl26_chng_frm_52wk_hgh_prc`

Percentage price change from the 52-week high price

- Field type: `MATRIX`
- Dataset: `model26` (Analyst Revisions)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 19
- Alphas generated: 36
- Coverage: 0.6839 (68.39%)
- Value score: Not reported
- Underutilized: no

### `mdl26_chng_frm_52wk_lw_prc`

Percentage change from the 52-week low price to the current price

- Field type: `MATRIX`
- Dataset: `model26` (Analyst Revisions)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 15
- Alphas generated: 23
- Coverage: 0.6839 (68.39%)
- Value score: Not reported
- Underutilized: no

### `mdl26_chng_rltv_t_cc_40_30`

Change relative to CAC 40 index over 30 days

- Field type: `MATRIX`
- Dataset: `model26` (Analyst Revisions)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 6
- Alphas generated: 10
- Coverage: 0.6837 (68.37%)
- Value score: Not reported
- Underutilized: no

### `mdl26_chng_rltv_t_cntry_bnchmrk_30`

Percentage change relative to the country benchmark over the last 30 trading days

- Field type: `MATRIX`
- Dataset: `model26` (Analyst Revisions)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 10
- Alphas generated: 14
- Coverage: 0.683 (68.30%)
- Value score: Not reported
- Underutilized: no

### `mdl26_chng_rltv_t_dj_stxx_600_30`

Change relative to DJ STOXX 600 index over 30 days

- Field type: `MATRIX`
- Dataset: `model26` (Analyst Revisions)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 6
- Alphas generated: 9
- Coverage: 0.6837 (68.37%)
- Value score: Not reported
- Underutilized: yes

### `mdl26_chng_rltv_t_fts_100_30`

Change relative to FTSE 100 index over 30 days

- Field type: `MATRIX`
- Dataset: `model26` (Analyst Revisions)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 4
- Alphas generated: 5
- Coverage: 0.6837 (68.37%)
- Value score: Not reported
- Underutilized: no

### `mdl26_chng_rltv_t_hng_sng_30`

Change relative to Hang Seng index over 30 days

- Field type: `MATRIX`
- Dataset: `model26` (Analyst Revisions)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 9
- Alphas generated: 9
- Coverage: 0.6837 (68.37%)
- Value score: Not reported
- Underutilized: yes

### `mdl26_chng_rltv_t_js_ll_shr_30`

Change relative to JSE All Share index over 30 days

- Field type: `MATRIX`
- Dataset: `model26` (Analyst Revisions)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 6
- Alphas generated: 7
- Coverage: 0.6837 (68.37%)
- Value score: Not reported
- Underutilized: yes

### `mdl26_chng_rltv_t_msc_f_30`

Change relative to MSCI EAFE index over 30 days

- Field type: `MATRIX`
- Dataset: `model26` (Analyst Revisions)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 7
- Alphas generated: 9
- Coverage: 0.6837 (68.37%)
- Value score: Not reported
- Underutilized: yes

### `mdl26_chng_rltv_t_msc_mf_30`

Change relative to MSCI Emerging Markets Free index over 30 days

- Field type: `MATRIX`
- Dataset: `model26` (Analyst Revisions)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 8
- Alphas generated: 9
- Coverage: 0.6837 (68.37%)
- Value score: Not reported
- Underutilized: yes

### `mdl26_chng_rltv_t_msc_pc_x_jp_30`

Change relative to MSCI Pacific excluding Japan index over 30 days

- Field type: `MATRIX`
- Dataset: `model26` (Analyst Revisions)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 3
- Alphas generated: 6
- Coverage: 0.6837 (68.37%)
- Value score: Not reported
- Underutilized: yes

### `mdl26_chng_rltv_t_msc_rp_30`

Change relative to MSCI Europe index over 30 days

- Field type: `MATRIX`
- Dataset: `model26` (Analyst Revisions)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 6
- Alphas generated: 6
- Coverage: 0.6837 (68.37%)
- Value score: Not reported
- Underutilized: yes

### `mdl26_chng_rltv_t_ndstry_bnchmrk_30`

Percentage change relative to the industry benchmark over the last 30 trading days

- Field type: `MATRIX`
- Dataset: `model26` (Analyst Revisions)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 15
- Alphas generated: 23
- Coverage: 0.683 (68.30%)
- Value score: Not reported
- Underutilized: yes

### `mdl26_chng_rltv_t_r1000_grwth_30`

Change relative to Russell 1000 Growth index over 30 days

- Field type: `MATRIX`
- Dataset: `model26` (Analyst Revisions)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 7
- Alphas generated: 9
- Coverage: 0.6837 (68.37%)
- Value score: Not reported
- Underutilized: yes

### `mdl26_chng_rltv_t_rssll_2000_30`

Change relative to Russell 2000 index over 30 days

- Field type: `MATRIX`
- Dataset: `model26` (Analyst Revisions)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 11
- Alphas generated: 12
- Coverage: 0.6837 (68.37%)
- Value score: Not reported
- Underutilized: yes

### `mdl26_chng_rltv_t_rssll_mdcp_30`

Change relative to Russell Midcap index over 30 days

- Field type: `MATRIX`
- Dataset: `model26` (Analyst Revisions)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 5
- Alphas generated: 6
- Coverage: 0.6837 (68.37%)
- Value score: Not reported
- Underutilized: yes

### `mdl26_chng_rltv_t_sp_400_30`

Change relative to S&P 400 index over 30 days

- Field type: `MATRIX`
- Dataset: `model26` (Analyst Revisions)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 5
- Alphas generated: 7
- Coverage: 0.6837 (68.37%)
- Value score: Not reported
- Underutilized: yes

### `mdl26_chng_rltv_t_sp_500_30`

Change relative to S&P 500 index over 30 days

- Field type: `MATRIX`
- Dataset: `model26` (Analyst Revisions)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 10
- Alphas generated: 14
- Coverage: 0.6837 (68.37%)
- Value score: Not reported
- Underutilized: yes

### `mdl26_chng_rltv_t_sp_600_30`

The stock’s 30-day percentage price change minus the S&P 600 index’s 30-day percentage change

- Field type: `MATRIX`
- Dataset: `model26` (Analyst Revisions)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 4
- Alphas generated: 7
- Coverage: 0.6837 (68.37%)
- Value score: Not reported
- Underutilized: no

### `mdl26_chng_rltv_t_sx_100_30`

Change relative to ASX 100 index over 30 days

- Field type: `MATRIX`
- Dataset: `model26` (Analyst Revisions)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 4
- Alphas generated: 5
- Coverage: 0.6837 (68.37%)
- Value score: Not reported
- Underutilized: yes

### `mdl26_chng_rltv_t_sx_200_30`

Change relative to ASX 200 index over 30 days

- Field type: `MATRIX`
- Dataset: `model26` (Analyst Revisions)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 6
- Alphas generated: 6
- Coverage: 0.6837 (68.37%)
- Value score: Not reported
- Underutilized: yes

### `mdl26_chng_rltv_t_sx_300_30`

Change relative to ASX 300 index over 30 days

- Field type: `MATRIX`
- Dataset: `model26` (Analyst Revisions)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 3
- Alphas generated: 17
- Coverage: 0.6837 (68.37%)
- Value score: Not reported
- Underutilized: yes

### `mdl26_chng_rltv_t_sx_ll_rd_30`

Change relative to ASX All Ordinaries over 30 days

- Field type: `MATRIX`
- Dataset: `model26` (Analyst Revisions)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 8
- Alphas generated: 20
- Coverage: 0.6837 (68.37%)
- Value score: Not reported
- Underutilized: no

### `mdl26_chng_rltv_t_tpx_30`

Stock’s 30-day percentage price change minus the TOPIX index’s 30-day percentage change

- Field type: `MATRIX`
- Dataset: `model26` (Analyst Revisions)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 5
- Alphas generated: 5
- Coverage: 0.6837 (68.37%)
- Value score: Not reported
- Underutilized: yes

### `mdl26_chng_rltv_t_tsx_cmpst_30`

Stock’s 30-day percentage price change minus the TSX Composite index’s 30-day percentage change

- Field type: `MATRIX`
- Dataset: `model26` (Analyst Revisions)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 7
- Alphas generated: 10
- Coverage: 0.6837 (68.37%)
- Value score: Not reported
- Underutilized: no

### `mdl26_dff_frm_200dy_mvng_vrg`

Difference between the current price and the 200-day moving average price

- Field type: `MATRIX`
- Dataset: `model26` (Analyst Revisions)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 15
- Alphas generated: 19
- Coverage: 0.6839 (68.39%)
- Value score: Not reported
- Underutilized: no

### `mdl26_dff_frm_50dy_mvng_vrg`

Difference between the current price and the 50-day moving average price

- Field type: `MATRIX`
- Dataset: `model26` (Analyst Revisions)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 15
- Alphas generated: 19
- Coverage: 0.6839 (68.39%)
- Value score: Not reported
- Underutilized: no

### `mdl26_dffrnc_frm_hstrcl_p`

difference from historical (Price/Earnings ratio)

- Field type: `MATRIX`
- Dataset: `model26` (Analyst Revisions)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 9
- Alphas generated: 14
- Coverage: 0.6535 (65.35%)
- Value score: Not reported
- Underutilized: no

### `mdl26_dffrnc_frm_hstrcl_prc_rt_rnngs`

Percent difference between the current P/E and the company’s historical median P/E

- Field type: `MATRIX`
- Dataset: `model26` (Analyst Revisions)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 22
- Alphas generated: 29
- Coverage: 0.6535 (65.35%)
- Value score: Not reported
- Underutilized: no

### `mdl26_divisor_fq1_earnings`

Scaling divisor used in calculations for FQ1 earnings

- Field type: `MATRIX`
- Dataset: `model26` (Analyst Revisions)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 7
- Alphas generated: 7
- Coverage: 0.5802 (58.02%)
- Value score: Not reported
- Underutilized: yes

### `mdl26_dsnc_bld_stmt_fq1_rnngs`

Number of days since any bold estimate was observed for fiscal quarter 1 earnings

- Field type: `MATRIX`
- Dataset: `model26` (Analyst Revisions)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 7
- Alphas generated: 11
- Coverage: 0.6491 (64.91%)
- Value score: Not reported
- Underutilized: yes

### `mdl26_dsnc_clstr_bgn_fq1_rnngs`

Number of days since the current revision cluster for Fiscal Quarter 1 earnings began

- Field type: `MATRIX`
- Dataset: `model26` (Analyst Revisions)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 5
- Alphas generated: 6
- Coverage: 0.5228 (52.28%)
- Value score: Not reported
- Underutilized: yes

### `mdl26_dsnc_clstr_dtctd_fq1_rnngs`

Number of days since a revision cluster was detected for fiscal quarter 1 earnings

- Field type: `MATRIX`
- Dataset: `model26` (Analyst Revisions)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 7
- Alphas generated: 8
- Coverage: 0.5972 (59.72%)
- Value score: Not reported
- Underutilized: yes

### `mdl26_dsnc_ngtv_bld_stmt_fq1_rnngs`

Number of days since the most recent negative bold estimate for Fiscal Quarter 1 earnings

- Field type: `MATRIX`
- Dataset: `model26` (Analyst Revisions)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 7
- Alphas generated: 11
- Coverage: 0.6535 (65.35%)
- Value score: Not reported
- Underutilized: yes

### `mdl26_dsnc_prd_srprs_flg_chg_fq1_rnngs`

Number of days since the predicted surprise flag last changed for fiscal quarter 1 earnings

- Field type: `MATRIX`
- Dataset: `model26` (Analyst Revisions)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 8
- Alphas generated: 9
- Coverage: 0.6491 (64.91%)
- Value score: Not reported
- Underutilized: yes

### `mdl26_dsnc_pstv_bld_stmt_fq1_rnngs`

Number of days since the last positive bold (significantly above consensus) estimate for fiscal quarter 1 earnings

- Field type: `MATRIX`
- Dataset: `model26` (Analyst Revisions)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 6
- Alphas generated: 8
- Coverage: 0.6721 (67.21%)
- Value score: Not reported
- Underutilized: yes

### `mdl26_ep_industry_percentile_fy1`

Percentile rank within industry of the Fiscal Year 1 earnings yield (E/P)

- Field type: `MATRIX`
- Dataset: `model26` (Analyst Revisions)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 78
- Alphas generated: 108
- Coverage: 0.6113 (61.13%)
- Value score: Not reported
- Underutilized: no

### `mdl26_ep_sector_percentile_fy1`

Percentile rank within sector of the Fiscal Year 1 earnings yield (E/P)

- Field type: `MATRIX`
- Dataset: `model26` (Analyst Revisions)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 126
- Alphas generated: 183
- Coverage: 0.6113 (61.13%)
- Value score: Not reported
- Underutilized: no

### `mdl26_ep_yield_smartestimate_fy1`

Earnings yield (earnings-to-price ratio) for next fiscal year based on StarMine SmartEstimate, expressed as a percentage

- Field type: `MATRIX`
- Dataset: `model26` (Analyst Revisions)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 58
- Alphas generated: 66
- Coverage: 0.612 (61.20%)
- Value score: Not reported
- Underutilized: no

### `mdl26_forward_pe_mean_fy1`

Forward price-to-earnings ratio using the mean analyst EPS estimate for Fiscal Year 1

- Field type: `MATRIX`
- Dataset: `model26` (Analyst Revisions)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 21
- Alphas generated: 25
- Coverage: 0.6491 (64.91%)
- Value score: Not reported
- Underutilized: no

### `mdl26_frwrd_p_stm_fy1`

Forward price-to-earnings ratio using StarMine SmartEstimate for Fiscal Year 1 EPS

- Field type: `MATRIX`
- Dataset: `model26` (Analyst Revisions)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 55
- Alphas generated: 218
- Coverage: 0.601 (60.10%)
- Value score: Not reported
- Underutilized: no

### `mdl26_grwth_nxt_yr_ndstry_prcntl_rnngs`

Industry percentile rank of next fiscal year’s earnings growth (SmartEstimate)

- Field type: `MATRIX`
- Dataset: `model26` (Analyst Revisions)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 14
- Alphas generated: 15
- Coverage: 0.5966 (59.66%)
- Value score: Not reported
- Underutilized: yes

### `mdl26_grwth_nxt_yr_sctr_prcntl_rnngs`

Sector percentile rank of next fiscal year’s earnings growth (SmartEstimate)

- Field type: `MATRIX`
- Dataset: `model26` (Analyst Revisions)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 11
- Alphas generated: 16
- Coverage: 0.5966 (59.66%)
- Value score: Not reported
- Underutilized: no

### `mdl26_grwth_ths_yr_ndstry_prcntl_rnngs`

Industry percentile rank of this fiscal year’s earnings growth (SmartEstimate)

- Field type: `MATRIX`
- Dataset: `model26` (Analyst Revisions)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 4
- Alphas generated: 4
- Coverage: 0.5228 (52.28%)
- Value score: Not reported
- Underutilized: no

### `mdl26_grwth_ths_yr_sctr_prcntl_rnngs`

Percentile rank versus sector peers of expected earnings growth for the current fiscal year higher indicates faster expected growth

- Field type: `MATRIX`
- Dataset: `model26` (Analyst Revisions)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 9
- Alphas generated: 10
- Coverage: 0.5228 (52.28%)
- Value score: Not reported
- Underutilized: no

### `mdl26_high_price_52`

high price 52 days

- Field type: `MATRIX`
- Dataset: `model26` (Analyst Revisions)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 3
- Alphas generated: 3
- Coverage: 0.7742 (77.42%)
- Value score: Not reported
- Underutilized: yes

### `mdl26_high_price_52_3`

Highest price recorded in the past 52 weeks

- Field type: `MATRIX`
- Dataset: `model26` (Analyst Revisions)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 9
- Alphas generated: 16
- Coverage: 0.6839 (68.39%)
- Value score: Not reported
- Underutilized: no

### `mdl26_last_fiscal_year_pe`

Price-to-earnings ratio using the last fiscal year’s actual earnings

- Field type: `MATRIX`
- Dataset: `model26` (Analyst Revisions)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 14
- Alphas generated: 15
- Coverage: 0.5737 (57.37%)
- Value score: Not reported
- Underutilized: no

### `mdl26_low_price_52`

low price 52 days

- Field type: `MATRIX`
- Dataset: `model26` (Analyst Revisions)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 4
- Alphas generated: 4
- Coverage: 0.7742 (77.42%)
- Value score: Not reported
- Underutilized: yes

### `mdl26_low_price_52_3`

low price 52 days

- Field type: `MATRIX`
- Dataset: `model26` (Analyst Revisions)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 6
- Alphas generated: 11
- Coverage: 0.6839 (68.39%)
- Value score: Not reported
- Underutilized: yes

### `mdl26_lst_ngtv_bld_stmt_fq1_rnngs`

Most recent negative bold Fiscal Quarter 1 earnings estimate value

- Field type: `MATRIX`
- Dataset: `model26` (Analyst Revisions)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 10
- Alphas generated: 19
- Coverage: 0.5233 (52.33%)
- Value score: Not reported
- Underutilized: yes

### `mdl26_lst_pstv_bld_stmt_fq1_rnngs`

Most recent positive bold Fiscal Quarter 1 earnings estimate value

- Field type: `MATRIX`
- Dataset: `model26` (Analyst Revisions)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 2
- Alphas generated: 5
- Coverage: 0.5028 (50.28%)
- Value score: Not reported
- Underutilized: yes

### `mdl26_lt_grwth_ndstry_prcntl`

Industry percentile rank of long-term growth

- Field type: `MATRIX`
- Dataset: `model26` (Analyst Revisions)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 3
- Alphas generated: 3
- Coverage: 0.367 (36.70%)
- Value score: Not reported
- Underutilized: yes

### `mdl26_lt_grwth_sctr_prcntl`

Sector percentile rank of long-term growth

- Field type: `MATRIX`
- Dataset: `model26` (Analyst Revisions)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 3
- Alphas generated: 3
- Coverage: 0.367 (36.70%)
- Value score: Not reported
- Underutilized: yes

### `mdl26_market_cap_l`

market cap Local Currency

- Field type: `MATRIX`
- Dataset: `model26` (Analyst Revisions)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 5
- Alphas generated: 5
- Coverage: 0.7741 (77.41%)
- Value score: Not reported
- Underutilized: yes

### `mdl26_market_cap_l_3`

Market capitalization in local currency

- Field type: `MATRIX`
- Dataset: `model26` (Analyst Revisions)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 32
- Alphas generated: 136
- Coverage: 0.6838 (68.38%)
- Value score: Not reported
- Underutilized: no

### `mdl26_market_cap_u`

market cap USD

- Field type: `MATRIX`
- Dataset: `model26` (Analyst Revisions)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 10
- Alphas generated: 17
- Coverage: 0.7741 (77.41%)
- Value score: Not reported
- Underutilized: yes

### `mdl26_market_cap_u_3`

Market capitalization in U.S. dollars

- Field type: `MATRIX`
- Dataset: `model26` (Analyst Revisions)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 52
- Alphas generated: 247
- Coverage: 0.6838 (68.38%)
- Value score: Not reported
- Underutilized: no

### `mdl26_mdn_hstrcl_f12m_prc_rt_rnngs`

Median historical forward 12-month price-to-earnings ratio for the company

- Field type: `MATRIX`
- Dataset: `model26` (Analyst Revisions)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 7
- Alphas generated: 9
- Coverage: 0.672 (67.20%)
- Value score: Not reported
- Underutilized: yes

### `mdl26_median_historical_f12m_pe`

Median historical Price-to-Earnings ratio for the last twelve months

- Field type: `MATRIX`
- Dataset: `model26` (Analyst Revisions)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 6
- Alphas generated: 11
- Coverage: 0.6721 (67.21%)
- Value score: Not reported
- Underutilized: yes

### `mdl26_mn_f_rvsnclstr_nlysts_fq1_rnngs`

Average revision amount among analysts in the detected revision cluster for Fiscal Quarter 1 earnings

- Field type: `MATRIX`
- Dataset: `model26` (Analyst Revisions)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 0
- Alphas generated: 0
- Coverage: 0.367 (36.70%)
- Value score: Not reported
- Underutilized: yes

### `mdl26_mn_stmt_prc_rt_fy1_rnngs`

Mean analyst estimate Price-to-Earnings ratio for FY1

- Field type: `MATRIX`
- Dataset: `model26` (Analyst Revisions)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 22
- Alphas generated: 37
- Coverage: 0.6491 (64.91%)
- Value score: Not reported
- Underutilized: yes

### `mdl26_mxmm_ngtv_bld_st_dff_fq1_rnngs`

Largest negative percent difference between any bold FQ1 earnings estimate and the consensus (most extreme below-consensus bold estimate)

- Field type: `MATRIX`
- Dataset: `model26` (Analyst Revisions)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 8
- Alphas generated: 9
- Coverage: 0.6535 (65.35%)
- Value score: Not reported
- Underutilized: yes

### `mdl26_mxmm_pstv_bld_st_dff_fq1_rnngs`

Largest positive difference between a bold FQ1 earnings estimate and the consensus

- Field type: `MATRIX`
- Dataset: `model26` (Analyst Revisions)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 7
- Alphas generated: 11
- Coverage: 0.672 (67.20%)
- Value score: Not reported
- Underutilized: yes

### `mdl26_nm_ngtv_bld_stmts_fq1_rnngs`

Count of negative bold (significantly below consensus) estimates for fiscal quarter 1 earnings

- Field type: `MATRIX`
- Dataset: `model26` (Analyst Revisions)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 22
- Alphas generated: 31
- Coverage: 0.601 (60.10%)
- Value score: Not reported
- Underutilized: yes

### `mdl26_nm_pstv_bld_stmts_fq1_rnngs`

Count of positive bold estimates for fiscal quarter 1 earnings

- Field type: `MATRIX`
- Dataset: `model26` (Analyst Revisions)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 45
- Alphas generated: 66
- Coverage: 0.6113 (61.13%)
- Value score: Not reported
- Underutilized: yes

### `mdl26_nm_rvsnclstr_nlysts_fq1_rnngs`

Count of analysts included in the current revision cluster for Fiscal Quarter 1 earnings

- Field type: `MATRIX`
- Dataset: `model26` (Analyst Revisions)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 7
- Alphas generated: 11
- Coverage: 0.5749 (57.49%)
- Value score: Not reported
- Underutilized: yes

### `mdl26_nm_stm_nlysts_fq1_rnngs`

Number of analyst estimates included in the SmartEstimate for FQ1 earnings

- Field type: `MATRIX`
- Dataset: `model26` (Analyst Revisions)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 8
- Alphas generated: 9
- Coverage: 0.6342 (63.42%)
- Value score: Not reported
- Underutilized: yes

### `mdl26_peg_mean_fy1`

PEG ratio computed using forward FY1 P/E from mean estimates and the corresponding growth estimate

- Field type: `MATRIX`
- Dataset: `model26` (Analyst Revisions)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 39
- Alphas generated: 83
- Coverage: 0.6233 (62.33%)
- Value score: Not reported
- Underutilized: no

### `mdl26_peg_smartestimate_fy1`

(Price/Earnings-to-growth) smartestimate FYEAR1

- Field type: `MATRIX`
- Dataset: `model26` (Analyst Revisions)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 43
- Alphas generated: 54
- Coverage: 0.5764 (57.64%)
- Value score: Not reported
- Underutilized: no

### `mdl26_preferred`

preferred

- Field type: `MATRIX`
- Dataset: `model26` (Analyst Revisions)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 19
- Alphas generated: 25
- Coverage: 0.6586 (65.86%)
- Value score: Not reported
- Underutilized: yes

### `mdl26_price_change_30`

Percentage price change over the last 30 trading days

- Field type: `MATRIX`
- Dataset: `model26` (Analyst Revisions)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 9
- Alphas generated: 13
- Coverage: 0.6837 (68.37%)
- Value score: Not reported
- Underutilized: no

### `mdl26_prsprise_flag_fq1_earnings`

Flag indicating the predicted surprise status such as positive, negative, or neutral for fiscal quarter 1 earnings

- Field type: `MATRIX`
- Dataset: `model26` (Analyst Revisions)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 12
- Alphas generated: 12
- Coverage: 0.601 (60.10%)
- Value score: Not reported
- Underutilized: yes

### `mdl26_prsprise_fq1_earnings`

Predicted earnings surprise amount for fiscal quarter 1, i.e., SmartEstimate minus consensus mean

- Field type: `MATRIX`
- Dataset: `model26` (Analyst Revisions)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 4
- Alphas generated: 4
- Coverage: 0.5737 (57.37%)
- Value score: Not reported
- Underutilized: yes

### `mdl26_rank`

Time series of the security’s percentile rank of the overall ARM score within its universe

- Field type: `MATRIX`
- Dataset: `model26` (Analyst Revisions)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 89
- Alphas generated: 121
- Coverage: 0.6586 (65.86%)
- Value score: Not reported
- Underutilized: no

### `mdl26_recommendations`

Recommendations component of ARM history capturing analyst recommendation changes and momentum

- Field type: `MATRIX`
- Dataset: `model26` (Analyst Revisions)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 7
- Alphas generated: 16
- Coverage: 0.6423 (64.23%)
- Value score: Not reported
- Underutilized: no

### `mdl26_revenue`

Revenue component of ARM history capturing analyst revenue estimate revisions

- Field type: `MATRIX`
- Dataset: `model26` (Analyst Revisions)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 29
- Alphas generated: 40
- Coverage: 0.6445 (64.45%)
- Value score: Not reported
- Underutilized: no

### `mdl26_revisions`

revisions

- Field type: `MATRIX`
- Dataset: `model26` (Analyst Revisions)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 61
- Alphas generated: 207
- Coverage: 0.6586 (65.86%)
- Value score: Not reported
- Underutilized: no

### `mdl26_rvsnclstr_flg_fq1_rnngs`

Flag indicating whether a revision cluster is present for Fiscal Quarter 1 earnings; e.g., -1 indicates no cluster detected

- Field type: `MATRIX`
- Dataset: `model26` (Analyst Revisions)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 7
- Alphas generated: 8
- Coverage: 0.5228 (52.28%)
- Value score: Not reported
- Underutilized: yes

### `mdl26_rvsnclstr_vg_rvsn_fq1_rnngs`

Average revision amount within the detected revision cluster for Fiscal Quarter 1 earnings

- Field type: `MATRIX`
- Dataset: `model26` (Analyst Revisions)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 10
- Alphas generated: 16
- Coverage: 0.5274 (52.74%)
- Value score: Not reported
- Underutilized: yes

### `mdl26_rvsnclstr_vg_rvsn_pr_fq1_rnngs`

revisioncluster(cluster of similar companies that are generally revised together) avg revision per FQTR1 earnings

- Field type: `MATRIX`
- Dataset: `model26` (Analyst Revisions)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 8
- Alphas generated: 11
- Coverage: 0.5966 (59.66%)
- Value score: Not reported
- Underutilized: yes

### `mdl26_score`

Time series of the overall ARM composite score (1–100) for the security

- Field type: `MATRIX`
- Dataset: `model26` (Analyst Revisions)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 34
- Alphas generated: 45
- Coverage: 0.6586 (65.86%)
- Value score: Not reported
- Underutilized: no

### `mdl26_secondary`

secondary

- Field type: `MATRIX`
- Dataset: `model26` (Analyst Revisions)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 9
- Alphas generated: 10
- Coverage: 0.5515 (55.15%)
- Value score: Not reported
- Underutilized: yes

### `mdl26_smartestimate_fq1_earnings`

StarMine SmartEstimate for fiscal Q1 earnings

- Field type: `MATRIX`
- Dataset: `model26` (Analyst Revisions)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 75
- Alphas generated: 91
- Coverage: 0.6113 (61.13%)
- Value score: Not reported
- Underutilized: yes

### `mdl26_smrtst_grwth_f12mt12m_rnngs`

Expected earnings growth from trailing 12 months to forward 12 months based on SmartEstimate

- Field type: `MATRIX`
- Dataset: `model26` (Analyst Revisions)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 7
- Alphas generated: 12
- Coverage: 0.5274 (52.74%)
- Value score: Not reported
- Underutilized: no

### `mdl26_smrtst_grwth_f24mf12m_rnngs`

Expected earnings growth from forward 12 months to forward 24 months based on SmartEstimate

- Field type: `MATRIX`
- Dataset: `model26` (Analyst Revisions)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 11
- Alphas generated: 16
- Coverage: 0.5749 (57.49%)
- Value score: Not reported
- Underutilized: no

### `mdl26_smrtst_grwth_nxt_yrths_yr_rnngs`

Expected earnings growth from this fiscal year to next fiscal year based on the StarMine SmartEstimate

- Field type: `MATRIX`
- Dataset: `model26` (Analyst Revisions)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 14
- Alphas generated: 17
- Coverage: 0.5972 (59.72%)
- Value score: Not reported
- Underutilized: no

### `mdl26_smrtst_grwth_ths_yrlst_yr_rnngs`

Earnings growth from last fiscal year to this fiscal year based on the StarMine SmartEstimate

- Field type: `MATRIX`
- Dataset: `model26` (Analyst Revisions)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 15
- Alphas generated: 20
- Coverage: 0.5233 (52.33%)
- Value score: Not reported
- Underutilized: no

### `mdl26_smrtst_pg_ndstry_prcntl_f12m`

Industry percentile ranking of the PEG ratio based on SmartEstimate and forward 12-month growth

- Field type: `MATRIX`
- Dataset: `model26` (Analyst Revisions)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 55
- Alphas generated: 78
- Coverage: 0.5802 (58.02%)
- Value score: Not reported
- Underutilized: no

### `mdl26_smrtst_pg_sctr_prcntl_f12m`

Sector percentile ranking of the PEG ratio based on SmartEstimate and forward 12-month growth

- Field type: `MATRIX`
- Dataset: `model26` (Analyst Revisions)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 127
- Alphas generated: 327
- Coverage: 0.5802 (58.02%)
- Value score: Not reported
- Underutilized: no

### `mdl26_stdv_rvsnclstr_nlysts_fq1_rnngs`

Standard deviation of revision amounts among analysts in the revision cluster for Fiscal Quarter 1 earnings

- Field type: `MATRIX`
- Dataset: `model26` (Analyst Revisions)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 1
- Alphas generated: 1
- Coverage: 0.367 (36.70%)
- Value score: Not reported
- Underutilized: yes

### `mdl26_stdv_stm_nlysts_fq1_rnngs`

Standard deviation of analyst estimates contributing to the FQ1 earnings SmartEstimate

- Field type: `MATRIX`
- Dataset: `model26` (Analyst Revisions)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 5
- Alphas generated: 7
- Coverage: 0.6335 (63.35%)
- Value score: Not reported
- Underutilized: yes

### `mdl26_stm_chng_fq1_rnngs_30`

Change in the SmartEstimate for FQ1 earnings over the past 30 days

- Field type: `MATRIX`
- Dataset: `model26` (Analyst Revisions)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 23
- Alphas generated: 30
- Coverage: 0.612 (61.20%)
- Value score: Not reported
- Underutilized: yes

### `mdl26_stm_prc_rt_fy1_rnngs`

Price-to-earnings ratio based on the StarMine SmartEstimate for FY1 earnings

- Field type: `MATRIX`
- Dataset: `model26` (Analyst Revisions)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 25
- Alphas generated: 57
- Coverage: 0.601 (60.10%)
- Value score: Not reported
- Underutilized: no

### `mdl26_stm_prr_fq1_rnngs_7`

The StarMine SmartEstimate for Fiscal Quarter 1 earnings as of seven days prior

- Field type: `MATRIX`
- Dataset: `model26` (Analyst Revisions)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 31
- Alphas generated: 47
- Coverage: 0.6113 (61.13%)
- Value score: Not reported
- Underutilized: yes

### `mdl26_traded_volume`

traded volume (in 1000s)

- Field type: `MATRIX`
- Dataset: `model26` (Analyst Revisions)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 5
- Alphas generated: 11
- Coverage: 0.7742 (77.42%)
- Value score: Not reported
- Underutilized: yes

### `mdl26_traded_volume_3`

Total traded volume of shares

- Field type: `MATRIX`
- Dataset: `model26` (Analyst Revisions)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 6
- Alphas generated: 8
- Coverage: 0.6838 (68.38%)
- Value score: Not reported
- Underutilized: no

### `mdl26_traded_volume_l`

Traded volume (in 1000s) - Local Currency

- Field type: `MATRIX`
- Dataset: `model26` (Analyst Revisions)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 12
- Alphas generated: 12
- Coverage: 0.7742 (77.42%)
- Value score: Not reported
- Underutilized: yes

### `mdl26_traded_volume_l_3`

traded volume (in 1000s)-Local Currency

- Field type: `MATRIX`
- Dataset: `model26` (Analyst Revisions)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 7
- Alphas generated: 7
- Coverage: 0.6838 (68.38%)
- Value score: Not reported
- Underutilized: no

### `mdl26_traded_volume_u`

traded volume (in 1000s)-USD

- Field type: `MATRIX`
- Dataset: `model26` (Analyst Revisions)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 5
- Alphas generated: 7
- Coverage: 0.7742 (77.42%)
- Value score: Not reported
- Underutilized: yes

### `mdl26_traded_volume_u_3`

traded volume (in 1000s)-USD

- Field type: `MATRIX`
- Dataset: `model26` (Analyst Revisions)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 13
- Alphas generated: 23
- Coverage: 0.6838 (68.38%)
- Value score: Not reported
- Underutilized: no

### `mdl26_yld_ndstry_prcntl_fy1_rnngs`

Industry percentile ranking of the dividend yield based on FY1 estimates

- Field type: `MATRIX`
- Dataset: `model26` (Analyst Revisions)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 48
- Alphas generated: 70
- Coverage: 0.6113 (61.13%)
- Value score: Not reported
- Underutilized: no

### `mdl26_yld_sctr_prcntl_fy1_rnngs`

Sector percentile ranking of the dividend yield based on FY1 estimates

- Field type: `MATRIX`
- Dataset: `model26` (Analyst Revisions)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 75
- Alphas generated: 101
- Coverage: 0.6113 (61.13%)
- Value score: Not reported
- Underutilized: no

### `mdl26_yld_stm_fy1_rnngs`

Dividend yield percentage estimated using StarMine SmartEstimate for fiscal year 1

- Field type: `MATRIX`
- Dataset: `model26` (Analyst Revisions)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 38
- Alphas generated: 56
- Coverage: 0.612 (61.20%)
- Value score: Not reported
- Underutilized: no

### `star_arm_country_rank`

Country-level percentile rank of the ARM signal (higher means stronger revisions vs country peers)

- Field type: `MATRIX`
- Dataset: `model26` (Analyst Revisions)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 74
- Alphas generated: 190
- Coverage: 0.6586 (65.86%)
- Value score: Not reported
- Underutilized: no

### `star_arm_global_rank`

Global percentile rank of the ARM signal (higher means stronger revisions vs global peers)

- Field type: `MATRIX`
- Dataset: `model26` (Analyst Revisions)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 73
- Alphas generated: 150
- Coverage: 0.6586 (65.86%)
- Value score: Not reported
- Underutilized: no

### `star_arm_pref_earnings_score`

Percentile sub-score for the company’s preferred earnings metric revisions used by ARM; contributes to the overall ARM score

- Field type: `MATRIX`
- Dataset: `model26` (Analyst Revisions)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 148
- Alphas generated: 323
- Coverage: 0.6586 (65.86%)
- Value score: Not reported
- Underutilized: no

### `star_arm_recommendations_score`

Percentile sub-score capturing analyst recommendation momentum; contributes to the overall ARM score

- Field type: `MATRIX`
- Dataset: `model26` (Analyst Revisions)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 12
- Alphas generated: 13
- Coverage: 0.6422 (64.22%)
- Value score: Not reported
- Underutilized: yes

### `star_arm_region_rank_decimal`

Regional percentile rank expressed as a decimal between 0 and 1 for the ARM signal

- Field type: `MATRIX`
- Dataset: `model26` (Analyst Revisions)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 57
- Alphas generated: 103
- Coverage: 0.6586 (65.86%)
- Value score: Not reported
- Underutilized: no

### `star_arm_revenue_score`

Percentile sub-score for revenue estimate revisions; contributes to the overall ARM score

- Field type: `MATRIX`
- Dataset: `model26` (Analyst Revisions)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 51
- Alphas generated: 71
- Coverage: 0.6445 (64.45%)
- Value score: Not reported
- Underutilized: no

### `star_arm_score`

Headline ARM composite score summarizing analyst estimate and recommendation revisions

- Field type: `MATRIX`
- Dataset: `model26` (Analyst Revisions)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 117
- Alphas generated: 225
- Coverage: 0.6586 (65.86%)
- Value score: Not reported
- Underutilized: no

### `star_arm_score_5`

Five-day moving average of the ARM composite (Analyst Revisions) score

- Field type: `MATRIX`
- Dataset: `model26` (Analyst Revisions)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 36
- Alphas generated: 75
- Coverage: 0.6586 (65.86%)
- Value score: Not reported
- Underutilized: no

### `star_arm_score_change_1m`

Change in the ARM composite score over the last 30 days

- Field type: `MATRIX`
- Dataset: `model26` (Analyst Revisions)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 14
- Alphas generated: 24
- Coverage: 0.6491 (64.91%)
- Value score: Not reported
- Underutilized: yes

### `star_arm_secondary_earnings_score`

Percentile sub-score for the secondary earnings metric revisions; contributes to the overall ARM score

- Field type: `MATRIX`
- Dataset: `model26` (Analyst Revisions)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 56
- Alphas generated: 82
- Coverage: 0.5515 (55.15%)
- Value score: Not reported
- Underutilized: no

### `suspect_data_indicator_any_earnings`

Indicator flag showing whether any earnings-related data (across forecast/reporting periods) is considered suspect; 1 = suspect, 0 = not suspect

- Field type: `MATRIX`
- Dataset: `model26` (Analyst Revisions)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 3
- Alphas generated: 3
- Coverage: 0.6335 (63.35%)
- Value score: Not reported
- Underutilized: yes

### `suspect_data_indicator_model`

Indicator that the ARM calculation/data for this record are suspect (1=flagged, 0=clean)

- Field type: `MATRIX`
- Dataset: `model26` (Analyst Revisions)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 7
- Alphas generated: 9
- Coverage: 0.5764 (57.64%)
- Value score: Not reported
- Underutilized: yes

### `suspect_data_indicator_quarter1_earnings`

Indicator that FQ1 earnings data are suspect (1=flagged, 0=clean)

- Field type: `MATRIX`
- Dataset: `model26` (Analyst Revisions)
- Category: Model
- Instrument type: `EQUITY`
- Region: `CHN`
- Universe: `TOP2000U`
- Delay: `1`
- Users: 4
- Alphas generated: 0
- Coverage: 0.6233 (62.33%)
- Value score: Not reported
- Underutilized: yes

## Cache notes

- This file is an account-specific snapshot of the BRAIN API.
- Run the helper with `--force` to refresh changing descriptions and metrics.
