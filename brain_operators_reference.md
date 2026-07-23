# WorldQuant BRAIN FASTEXPR Operator Reference

> Generated from the authenticated BRAIN `/operators` API on 2026-07-23T11:24:59+08:00.
> Account-specific snapshot: **83 unique operators**, **7 categories**, scopes: **REGULAR**.

## How an LLM should use this reference

1. Choose only operators whose listed scope matches the expression being generated.
2. Copy the API-provided syntax; do not invent parameters or parameter names.
3. Match operators to the data-field type. In particular, aggregate a VECTOR field with a Vector operator before applying scalar Time Series or Cross Sectional operators.
4. Treat `d` as a historical lookback/window where the signature uses it; other parameters retain the meaning described by the API.
5. Confirm that the selected region, universe, delay, and data fields are compatible before simulation.

## Scope meanings

- **REGULAR** — available in a Regular Alpha expression.
- **SELECTION** — available in the Selection expression of a SuperAlpha.
- **COMBO** — available in the Combo expression of a SuperAlpha.

## Category guide

- **Arithmetic** — Element-wise mathematical transformations and combinations. Use these to construct, scale, or reshape a raw signal.
- **Cross Sectional** — Operations comparing instruments on the same date. Use these to rank, normalize, or neutralize a signal across the current universe.
- **Group** — Within-group aggregation, ranking, filling, and neutralization. Use these to compare instruments within industries, sectors, or custom groups.
- **Logical** — Boolean comparisons and conditional selection. Use these to gate a signal or express rule-based market conditions.
- **Time Series** — Operations across each instrument's historical observations. Use these for trends, changes, rolling statistics, persistence, and temporal risk.
- **Transformational** — State, bucketing, filtering, and signal-shaping transformations. Use these to control when and how an alpha changes.
- **Vector** — Aggregation of VECTOR data fields into scalar matrix values. Apply one of these before scalar operators when a data field is vector-valued.

## Contents

- [Arithmetic](#arithmetic) (16 operators)
- [Cross Sectional](#cross-sectional) (6 operators)
- [Group](#group) (10 operators)
- [Logical](#logical) (11 operators)
- [Time Series](#time-series) (30 operators)
- [Transformational](#transformational) (3 operators)
- [Vector](#vector) (7 operators)

## Arithmetic

Element-wise mathematical transformations and combinations. Use these to construct, scale, or reshape a raw signal.

### `abs`

**Syntax**

```text
abs(x)
```

**Scopes:** `REGULAR`
**Access level:** ALL
**Additional API documentation:** `/operators/abs`

**What it does and why to use it**

Returns the absolute value of a number, removing any negative sign.

### `add`

**Syntax**

```text
add(x, y, filter = false), x + y
```

**Scopes:** `REGULAR`
**Access level:** ALL
**Additional API documentation:** `/operators/add`

**What it does and why to use it**

Adds two or more inputs element wise. Set filter=true to treat NaNs as 0 before summing.

### `densify`

**Syntax**

```text
densify(x)
```

**Scopes:** `REGULAR`
**Access level:** ALL
**Additional API documentation:** `/operators/densify`

**What it does and why to use it**

Converts a grouping field of many buckets into lesser number of only available buckets so as to make working with grouping fields computationally efficient

### `divide`

**Syntax**

```text
divide(x, y), x / y
```

**Scopes:** `REGULAR`
**Access level:** ALL

**What it does and why to use it**

Returns x divided by y (x / y). Note: dividing by zero raises an error; to avoid it, use divide(x, add(y, 0.0001)); adding a small epsilon to the denominator prevents divide-by-zero errors.

### `inverse`

**Syntax**

```text
inverse(x)
```

**Scopes:** `REGULAR`
**Access level:** ALL

**What it does and why to use it**

Returns the reciprocal of x (1 / x). Note: errors when x = 0; to avoid it, use inverse(add(x, 0.0001)); adding a small epsilon prevents divide-by-zero errors.

### `log`

**Syntax**

```text
log(x)
```

**Scopes:** `REGULAR`
**Access level:** ALL
**Additional API documentation:** `/operators/log`

**What it does and why to use it**

Calculates the natural logarithm of the input value. Commonly used to transform data that has positive values.

### `max`

**Syntax**

```text
max(x, y, ..)
```

**Scopes:** `REGULAR`
**Access level:** ALL
**Additional API documentation:** `/operators/max`

**What it does and why to use it**

Maximum value of all inputs. At least 2 inputs are required

### `min`

**Syntax**

```text
min(x, y ..)
```

**Scopes:** `REGULAR`
**Access level:** ALL
**Additional API documentation:** `/operators/min`

**What it does and why to use it**

Minimum value of all inputs. At least 2 inputs are required

### `multiply`

**Syntax**

```text
multiply(x ,y, ... , filter=false), x * y
```

**Scopes:** `REGULAR`
**Access level:** ALL
**Additional API documentation:** `/operators/multiply`

**What it does and why to use it**

Multiplies two or more inputs element wise. Set filter=true to treat NaNs as 0 before multiplication

### `pasteurize`

**Syntax**

```text
pasteurize(x)
```

**Scopes:** `REGULAR`

**What it does and why to use it**

Set to NaN if x is INF or if the underlying instrument is not in the Alpha universe. This operator may help reduce outliers.

Input: Value of 7 instruments at day t: (2, 3, 5, INF, 3, 8, 10), where value 10 does not belong in Alpha universe
Output: (2, 3, 5, NaN, 3, 8, NaN)

### `power`

**Syntax**

```text
power(x, y)
```

**Scopes:** `REGULAR`
**Access level:** ALL
**Additional API documentation:** `/operators/power`

**What it does and why to use it**

Returns x raised to the power of y (x ^ y). Note: power(x, y) can drop the sign of x when y is non-integer; use signed_power(x, y) to preserve the sign of x.

### `reverse`

**Syntax**

```text
reverse(x)
```

**Scopes:** `REGULAR`
**Access level:** ALL

**What it does and why to use it**

- x

### `sign`

**Syntax**

```text
sign(x)
```

**Scopes:** `REGULAR`
**Access level:** ALL
**Additional API documentation:** `/operators/sign`

**What it does and why to use it**

Returns the sign of a number: +1 for positive, -1 for negative, and 0 for zero. If the input is NaN, returns NaN.

Input: Value of 7 instruments at day t: (2, -3, 5, 6, 3, NaN, -10)
Output: (1, -1, 1, 1, 1, NaN, -1)

### `signed_power`

**Syntax**

```text
signed_power(x, y)
```

**Scopes:** `REGULAR`
**Access level:** ALL
**Additional API documentation:** `/operators/signed_power`

**What it does and why to use it**

x raised to the power of y such that final result preserves sign of x

### `sqrt`

**Syntax**

```text
sqrt(x)
```

**Scopes:** `REGULAR`
**Access level:** ALL
**Additional API documentation:** `/operators/sqrt`

**What it does and why to use it**

Returns the non-negative square root of x. Equivalent to power(x, 0.5). Note: for x < 0 the result is undefined; to retain the sign of x, use signed_power(x, 0.5) instead.

### `subtract`

**Syntax**

```text
subtract(x, y, filter=false), x - y
```

**Scopes:** `REGULAR`
**Access level:** ALL
**Additional API documentation:** `/operators/subtract`

**What it does and why to use it**

Subtracts inputs left to right: x ? y ? … Supports two or more inputs. Set filter=true to treat NaNs as 0 before subtraction.

## Cross Sectional

Operations comparing instruments on the same date. Use these to rank, normalize, or neutralize a signal across the current universe.

### `normalize`

**Syntax**

```text
normalize(x, useStd = false, limit = 0.0)
```

**Scopes:** `REGULAR`
**Access level:** ALL
**Additional API documentation:** `/operators/normalize`

**What it does and why to use it**

Centers a daily cross section by subtracting the market mean; optionally divide by the cross sectional standard deviation and clamp the result to [?limit, +limit]. NaNs are ignored in mean/std.

### `quantile`

**Syntax**

```text
quantile(x, driver = gaussian, sigma = 1.0)
```

**Scopes:** `REGULAR`
**Access level:** ALL
**Additional API documentation:** `/operators/quantile`

**What it does and why to use it**

Ranks and shifts a vector of Alpha values, then applies a chosen statistical distribution (gaussian, cauchy, or uniform) to reduce outliers. The sigma parameter controls the scale of the output.

### `rank`

**Syntax**

```text
rank(x, rate=2)
```

**Scopes:** `REGULAR`
**Access level:** ALL
**Additional API documentation:** `/operators/rank`

**What it does and why to use it**

Ranks the values of the input x among all instruments, returning numbers evenly spaced between 0.0 and 1.0. Useful for normalizing data and reducing the impact of outliers.

### `scale`

**Syntax**

```text
scale(x, scale=1, longscale=1, shortscale=1)
```

**Scopes:** `REGULAR`
**Access level:** ALL
**Additional API documentation:** `/operators/scale`

**What it does and why to use it**

Scales the input so that the sum of absolute values across all instruments equals a specified book size. Allows separate scaling for long and short positions using optional parameters.

### `winsorize`

**Syntax**

```text
winsorize(x, std=4)
```

**Scopes:** `REGULAR`
**Access level:** ALL
**Additional API documentation:** `/operators/winsorize`

**What it does and why to use it**

Winsorize limits values in a data to within a specified number of standard deviations from the mean, reducing the impact of extreme outliers. Note: recommended std values range from 2 to 5: std = 2, 3, 4, 5 removes approximately 4.5%, 0.27%, 0.01%, and 0.0001% of extreme values, respectively (higher std removes fewer extremes).

### `zscore`

**Syntax**

```text
zscore(x)
```

**Scopes:** `REGULAR`
**Access level:** ALL
**Additional API documentation:** `/operators/zscore`

**What it does and why to use it**

Z-score is a numerical measurement that describes a value's relationship to the mean of a group of values. Z-score is measured in terms of standard deviations from the mean

## Group

Within-group aggregation, ranking, filling, and neutralization. Use these to compare instruments within industries, sectors, or custom groups.

### `group_backfill`

**Syntax**

```text
group_backfill(x, group, d, std = 4.0)
```

**Scopes:** `REGULAR`
**Access level:** ALL
**Additional API documentation:** `/operators/group_backfill`

**What it does and why to use it**

Fills missing (NaN) values for instruments within the same group by calculating a winsorized mean of all non-NaN values over the past d days. The winsorized mean is computed by trimming extreme values based on a specified standard deviation multiplier (std, default 4.0).

### `group_cartesian_product`

**Syntax**

```text
group_cartesian_product(g1, g2)
```

**Scopes:** `REGULAR`

**What it does and why to use it**

Merge two groups into one group. If originally there are len_1 and len_2 group indices in g1 and g2, there will be len_1 * len_2 indices in the new group.

### `group_count`

**Syntax**

```text
group_count(x, group)
```

**Scopes:** `REGULAR`

**What it does and why to use it**

Gives the number of instruments in the same group (e.g. sector) which have valid values of x. For example, x=1 gives the number of instruments in each group (without regard for whether any particular field has valid data). This operator improves weight coverage and may help to reduce drawdown risk.

### `group_mean`

**Syntax**

```text
group_mean(x, weight, group)
```

**Scopes:** `REGULAR`
**Access level:** ALL
**Additional API documentation:** `/operators/group_mean`

**What it does and why to use it**

Calculates the harmonic mean of a data field within each specified group.

### `group_neutralize`

**Syntax**

```text
group_neutralize(x, group)
```

**Scopes:** `REGULAR`
**Access level:** ALL
**Additional API documentation:** `/operators/group_neutralize`

**What it does and why to use it**

Neutralizes Alpha values within each specified group by subtracting the group mean from each value. Groups can be industry, sector, country, or any custom grouping.

### `group_rank`

**Syntax**

```text
group_rank(x, group)
```

**Scopes:** `REGULAR`
**Access level:** ALL
**Additional API documentation:** `/operators/group_rank`

**What it does and why to use it**

Ranks each element within its group based on the input field, assigning a value between 0.0 and 1.0. This helps compare items within the same group, such as stocks in the same industry.

### `group_scale`

**Syntax**

```text
group_scale(x, group)
```

**Scopes:** `REGULAR`
**Access level:** ALL
**Additional API documentation:** `/operators/group_scale`

**What it does and why to use it**

Normalizes values within each group to a range between 0 and 1, making data comparable across different groups.

### `group_std_dev`

**Syntax**

```text
group_std_dev(x, group)
```

**Scopes:** `REGULAR`

**What it does and why to use it**

All elements in group equals to the standard deviation of the group.

### `group_sum`

**Syntax**

```text
group_sum(x, group)
```

**Scopes:** `REGULAR`

**What it does and why to use it**

Sum of x for all instruments in the same group.

### `group_zscore`

**Syntax**

```text
group_zscore(x, group)
```

**Scopes:** `REGULAR`
**Access level:** ALL
**Additional API documentation:** `/operators/group_zscore`

**What it does and why to use it**

Calculates the Z-score of each value within its group, showing how far each value is from the group mean in terms of standard deviations. Useful for comparing values relative to their group.

## Logical

Boolean comparisons and conditional selection. Use these to gate a signal or express rule-based market conditions.

### `and`

**Syntax**

```text
and(input1, input2)
```

**Scopes:** `REGULAR`
**Access level:** ALL

**What it does and why to use it**

Returns 1 ('true') if both inputs are 1 ('true'). Otherwise, returns 0 ('false').

### `equal`

**Syntax**

```text
input1 == input2
```

**Scopes:** `REGULAR`
**Access level:** ALL

**What it does and why to use it**

Returns 1 ('true') if input1 and input2 are the same. Otherwise, returns 0 ('false').

### `greater`

**Syntax**

```text
input1 > input2
```

**Scopes:** `REGULAR`
**Access level:** ALL

**What it does and why to use it**

Returns 1 ('true') if input1 is a larger than input2. Otherwise, returns 0 ('false').

### `greater_equal`

**Syntax**

```text
input1 >= input2
```

**Scopes:** `REGULAR`
**Access level:** ALL

**What it does and why to use it**

Returns 1 ('true') if input1 is a larger or the same as input2. Otherwise, returns 0 ('false').

### `if_else`

**Syntax**

```text
if_else(input1, input2, input 3)
```

**Scopes:** `REGULAR`
**Access level:** ALL
**Additional API documentation:** `/operators/if_else`

**What it does and why to use it**

The if_else operator returns one of two values based on a condition. If the condition is true, it returns the first value; if false, it returns the second value.

### `is_nan`

**Syntax**

```text
is_nan(input)
```

**Scopes:** `REGULAR`
**Access level:** ALL
**Additional API documentation:** `/operators/is_nan`

**What it does and why to use it**

If (input == NaN) return 1 else return 0

### `less`

**Syntax**

```text
input1 < input2
```

**Scopes:** `REGULAR`
**Access level:** ALL

**What it does and why to use it**

Returns 1 ('true') if input1 is a smaller than input2. Otherwise, returns 0 ('false').

### `less_equal`

**Syntax**

```text
input1 <= input2
```

**Scopes:** `REGULAR`
**Access level:** ALL

**What it does and why to use it**

Returns 1 ('true') if input1 is a smaller or the same as input2. Otherwise, returns 0 ('false').

### `not`

**Syntax**

```text
not(x)
```

**Scopes:** `REGULAR`
**Access level:** ALL

**What it does and why to use it**

Returns the logical negation of x. Returns 0 when x is 1 (‘true’) and 1 when x is 0 (‘false’).

### `not_equal`

**Syntax**

```text
input1!= input2
```

**Scopes:** `REGULAR`
**Access level:** ALL

**What it does and why to use it**

Returns 1 ('true') if input1 and input2 are different numbers. Otherwise, returns 0 ('false').

### `or`

**Syntax**

```text
or(input1, input2)
```

**Scopes:** `REGULAR`
**Access level:** ALL

**What it does and why to use it**

Returns 1 if either input is true (either input1 or input2 has a value of 1), otherwise it returns 0.

## Time Series

Operations across each instrument's historical observations. Use these for trends, changes, rolling statistics, persistence, and temporal risk.

### `days_from_last_change`

**Syntax**

```text
days_from_last_change(x)
```

**Scopes:** `REGULAR`
**Access level:** ALL
**Additional API documentation:** `/operators/days_from_last_change`

**What it does and why to use it**

Calculates the number of days since the last change in the value of a given variable.

### `hump`

**Syntax**

```text
hump(x, hump = 0.01)
```

**Scopes:** `REGULAR`
**Access level:** ALL
**Additional API documentation:** `/operators/hump`

**What it does and why to use it**

Limits amount and magnitude of changes in input (thus reducing turnover)

### `kth_element`

**Syntax**

```text
kth_element(x, d, k, ignore=“NaN”)
```

**Scopes:** `REGULAR`
**Access level:** ALL
**Additional API documentation:** `/operators/kth_element`

**What it does and why to use it**

Returns the K-th value from a time series by looking back over a specified number of (‘d’) days, with the option to ignore certain values. Commonly used for backfilling missing data.

### `last_diff_value`

**Syntax**

```text
last_diff_value(x, d)
```

**Scopes:** `REGULAR`
**Access level:** ALL
**Additional API documentation:** `/operators/last_diff_value`

**What it does and why to use it**

Returns the most recent value of x from the past d days that is different from the current value of x.

### `ts_arg_max`

**Syntax**

```text
ts_arg_max(x, d)
```

**Scopes:** `REGULAR`
**Access level:** ALL
**Additional API documentation:** `/operators/ts_arg_max`

**What it does and why to use it**

Returns the number of days since the maximum value occurred in the last d days of a time series. If today's value is the maximum, returns 0; if it was yesterday, returns 1, and so on.

### `ts_arg_min`

**Syntax**

```text
ts_arg_min(x, d)
```

**Scopes:** `REGULAR`
**Access level:** ALL
**Additional API documentation:** `/operators/ts_arg_min`

**What it does and why to use it**

Returns the number of days since the minimum value occurred in a time series over the past d days. If today's value is the minimum, returns 0; if it was yesterday, returns 1, and so on.

### `ts_av_diff`

**Syntax**

```text
ts_av_diff(x, d)
```

**Scopes:** `REGULAR`
**Access level:** ALL
**Additional API documentation:** `/operators/ts_av_diff`

**What it does and why to use it**

Calculates the difference between a value and its mean over a specified period, ignoring NaN values in the mean calculation. In short, it returns x – ts_mean(x, d) with NaNs ignored.

### `ts_backfill`

**Syntax**

```text
ts_backfill(x,lookback = d, k=1)
```

**Scopes:** `REGULAR`
**Access level:** ALL
**Additional API documentation:** `/operators/ts_backfill`

**What it does and why to use it**

Replaces missing (NaN) values in a time series with the most recent valid value from a specified lookback window, improving data coverage and reducing risk from missing data.

### `ts_corr`

**Syntax**

```text
ts_corr(x, y, d)
```

**Scopes:** `REGULAR`
**Access level:** ALL
**Additional API documentation:** `/operators/ts_corr`

**What it does and why to use it**

Calculates the Pearson correlation between two variables, x and y, over the past d days, showing how closely they move together.

### `ts_count_nans`

**Syntax**

```text
ts_count_nans(x ,d)
```

**Scopes:** `REGULAR`
**Access level:** ALL
**Additional API documentation:** `/operators/ts_count_nans`

**What it does and why to use it**

Counts the number of missing (NaN) values in a data series over a specified number of days.

### `ts_covariance`

**Syntax**

```text
ts_covariance(y, x, d)
```

**Scopes:** `REGULAR`
**Access level:** ALL
**Additional API documentation:** `/operators/ts_covariance`

**What it does and why to use it**

Calculates the covariance between two time-series variables, y and x, over the past d days. Useful for measuring how two variables move together within a specified historical window.

### `ts_decay_linear`

**Syntax**

```text
ts_decay_linear(x, d, dense = false)
```

**Scopes:** `REGULAR`
**Access level:** ALL
**Additional API documentation:** `/operators/ts_decay_linear`

**What it does and why to use it**

Applies a linear decay to time-series data over a set number of days, smoothing the data by averaging recent values and reducing the impact of older or missing data.

### `ts_delay`

**Syntax**

```text
ts_delay(x, d)
```

**Scopes:** `REGULAR`
**Access level:** ALL
**Additional API documentation:** `/operators/ts_delay`

**What it does and why to use it**

Returns the value of a variable x from d days ago. Use this operator to access historical data points by specifying the desired time lag in days.

### `ts_delta`

**Syntax**

```text
ts_delta(x, d)
```

**Scopes:** `REGULAR`
**Access level:** ALL
**Additional API documentation:** `/operators/ts_delta`

**What it does and why to use it**

Calculates the difference between a value and its delayed version over a specified period. Useful for measuring changes or momentum in time-series data.

### `ts_ir`

**Syntax**

```text
ts_ir(x, d)
```

**Scopes:** `REGULAR`

**What it does and why to use it**

Return information ratio ts_mean(x, d) / ts_std_dev(x, d)

### `ts_kurtosis`

**Syntax**

```text
ts_kurtosis(x, d)
```

**Scopes:** `REGULAR`
**Additional API documentation:** `/operators/ts_kurtosis`

**What it does and why to use it**

Returns kurtosis of x for the last d days

### `ts_max_diff`

**Syntax**

```text
ts_max_diff(x, d)
```

**Scopes:** `REGULAR`

**What it does and why to use it**

Returns x - ts_max(x, d)

### `ts_mean`

**Syntax**

```text
ts_mean(x, d)
```

**Scopes:** `REGULAR`
**Access level:** ALL
**Additional API documentation:** `/operators/ts_mean`

**What it does and why to use it**

Calculates the simple average (mean) value of a variable x over the past d days.

### `ts_product`

**Syntax**

```text
ts_product(x, d)
```

**Scopes:** `REGULAR`
**Access level:** ALL
**Additional API documentation:** `/operators/ts_product`

**What it does and why to use it**

Returns the product of the values of x over the past d days. Useful for calculating geometric means and compounding returns or growth rates.

### `ts_quantile`

**Syntax**

```text
ts_quantile(x,d, driver="gaussian" )
```

**Scopes:** `REGULAR`
**Access level:** ALL
**Additional API documentation:** `/operators/ts_quantile`

**What it does and why to use it**

Calculates the ts_rank of the input and transforms it using the inverse cumulative distribution function (quantile function) of a specified probability distribution (default: Gaussian/normal). This helps to normalize or reshape the distribution of your data over a rolling window.

### `ts_rank`

**Syntax**

```text
ts_rank(x, d, constant = 0)
```

**Scopes:** `REGULAR`
**Access level:** ALL
**Additional API documentation:** `/operators/ts_rank`

**What it does and why to use it**

Ranks the value of a variable for each instrument over a specified number of past days, returning the rank of the current value (optionally adjusted by a constant). Useful for normalizing time-series data and highlighting relative performance over time.

### `ts_regression`

**Syntax**

```text
ts_regression(y, x, d, lag = 0, rettype = 0)
```

**Scopes:** `REGULAR`
**Access level:** ALL
**Additional API documentation:** `/operators/ts_regression`

**What it does and why to use it**

Returns various parameters related to regression function

### `ts_returns`

**Syntax**

```text
ts_returns (x, d, mode = 1)
```

**Scopes:** `REGULAR`
**Additional API documentation:** `/operators/ts_returns`

**What it does and why to use it**

Returns the relative change in the x value

### `ts_scale`

**Syntax**

```text
ts_scale(x, d, constant = 0)
```

**Scopes:** `REGULAR`
**Access level:** ALL
**Additional API documentation:** `/operators/ts_scale`

**What it does and why to use it**

Scales a time series to a 0–1 range based on its minimum and maximum values over a specified period, with an optional constant shift.

### `ts_std_dev`

**Syntax**

```text
ts_std_dev(x, d)
```

**Scopes:** `REGULAR`
**Access level:** ALL
**Additional API documentation:** `/operators/ts_std_dev`

**What it does and why to use it**

Calculates the standard deviation of a data series x over the past d days, measuring how much the values deviate from their mean during that period.

### `ts_step`

**Syntax**

```text
ts_step(1)
```

**Scopes:** `REGULAR`
**Access level:** ALL
**Additional API documentation:** `/operators/ts_step`

**What it does and why to use it**

Returns a counter of days, incrementing by one each day.

### `ts_sum`

**Syntax**

```text
ts_sum(x, d)
```

**Scopes:** `REGULAR`
**Access level:** ALL

**What it does and why to use it**

Sum values of x for the past d days.

### `ts_target_tvr_decay`

**Syntax**

```text
ts_target_tvr_decay(x, lambda_min=0, lambda_max=1, target_tvr=0.1)
```

**Scopes:** `REGULAR`

**What it does and why to use it**

Tune "ts_decay" to have a turnover equal to a certain target, with optimization weight range between lambda_min, lambda_max

### `ts_target_tvr_hump`

**Syntax**

```text
ts_target_tvr_hump(x, lambda_min=0, lambda_max=1, target_tvr=0.1)
```

**Scopes:** `REGULAR`

**What it does and why to use it**

Tune "hump" to have a turnover equal to a certain target with optimization weight range between lambda_min, lambda_max.

### `ts_zscore`

**Syntax**

```text
ts_zscore(x, d)
```

**Scopes:** `REGULAR`
**Access level:** ALL
**Additional API documentation:** `/operators/ts_zscore`

**What it does and why to use it**

Calculates the Z-score of a time series, showing how far today's value is from the recent average, measured in standard deviations. Useful for standardizing and comparing values over time.

## Transformational

State, bucketing, filtering, and signal-shaping transformations. Use these to control when and how an alpha changes.

### `bucket`

**Syntax**

```text
bucket(rank(x), range=“0, 1, 0.1”, skipBoth=False, NaNGroup=False)
or
bucket(rank(x), buckets = “2,5,6,7,10”, skipBoth=False, NaNGroup=False)
```

**Scopes:** `REGULAR`
**Access level:** ALL
**Additional API documentation:** `/operators/bucket`

**What it does and why to use it**

The bucket operator creates custom groups by dividing data into buckets (ranges) based on ranked values of any data field. These buckets can then be used with group operators like group_neutralize, group_rank, group_zscore etc.

### `tail`

**Syntax**

```text
tail(x, lower = 0, upper = 0, newval = 0)
```

**Scopes:** `REGULAR`
**Additional API documentation:** `/operators/tail`

**What it does and why to use it**

If (x > lower AND x < upper) return newval, else return x. Lower, upper, newval should be constants

### `trade_when`

**Syntax**

```text
trade_when(x, y, z)
```

**Scopes:** `REGULAR`
**Access level:** ALL
**Additional API documentation:** `/operators/trade_when`

**What it does and why to use it**

The trade_when operator changes Alpha values only when a specific condition is met, keeps previous values otherwise, and can close positions by assigning NaN under an exit condition. It is useful for reducing turnover and controlling when trades are executed.

## Vector

Aggregation of VECTOR data fields into scalar matrix values. Apply one of these before scalar operators when a data field is vector-valued.

### `vec_avg`

**Syntax**

```text
vec_avg(x)
```

**Scopes:** `REGULAR`
**Access level:** ALL
**Additional API documentation:** `/operators/vec_avg`

**What it does and why to use it**

Calculates the mean (average) of all elements in a vector field for each instrument and date, converting vector data to a single matrix value.

### `vec_count`

**Syntax**

```text
vec_count(x)
```

**Scopes:** `REGULAR`

**What it does and why to use it**

Number of elements in vector field x

### `vec_max`

**Syntax**

```text
vec_max(x)
```

**Scopes:** `REGULAR`

**What it does and why to use it**

Maximum value form vector field x

### `vec_min`

**Syntax**

```text
vec_min(x)
```

**Scopes:** `REGULAR`

**What it does and why to use it**

Minimum value form vector field x

### `vec_range`

**Syntax**

```text
vec_range(x)
```

**Scopes:** `REGULAR`

**What it does and why to use it**

Difference between maximum and minimum element in vector field x

### `vec_stddev`

**Syntax**

```text
vec_stddev(x)
```

**Scopes:** `REGULAR`

**What it does and why to use it**

Standard Deviation of vector field x

### `vec_sum`

**Syntax**

```text
vec_sum(x)
```

**Scopes:** `REGULAR`
**Access level:** ALL
**Additional API documentation:** `/operators/vec_sum`

**What it does and why to use it**

Calculates the sum of all values in a vector field.

## Generation notes

- This is an account-specific snapshot; operator access can change.
- Definitions and descriptions are sourced from the BRAIN API.
- Category-purpose text and LLM usage guidance are explanatory annotations.
- Regenerate this file after platform or account-access changes.
