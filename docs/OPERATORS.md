# Operator inputs and outputs

Generated with `python run_alpha_research.py operators --output docs/OPERATORS.md`. The compiler enforces these before anything is sent to BRAIN.

- **data**: MATRIX field, expression or number: one value per stock per day
- **vector**: raw VECTOR field: many values per stock per day
- **group**: grouping such as industry, or an operator that returns a group
- **window**: whole number of days (or count), 1 or more
- **number**: constant number
- **flag**: true or false
- **text**: fixed word or quoted text

## Arithmetic

| Operator | What it does |
|---|---|
| `abs(x: data) -> data` | Returns the absolute value of a number, removing any negative sign |
| `add(x: data, y: data, ..., filter: flag = false) -> data` | Adds two or more inputs element wise |
| `densify(x: group) -> group` | Converts a grouping field of many buckets into lesser number of only available buckets so as to make working with grouping fields computationally efficient |
| `divide(x: data, y: data) -> data` | Returns x divided by y (x / y) |
| `inverse(x: data) -> data` | Returns the reciprocal of x (1 / x) |
| `log(x: data) -> data` | Calculates the natural logarithm of the input value |
| `max(x: data, y: data, ...) -> data` | Maximum value of all inputs |
| `min(x: data, y: data, ...) -> data` | Minimum value of all inputs |
| `multiply(x: data, y: data, ..., filter: flag = false) -> data` | Multiplies two or more inputs element wise |
| `pasteurize(x: data) -> data` | Set to NaN if x is INF or if the underlying instrument is not in the Alpha universe |
| `power(x: data, y: data) -> data` | Returns x raised to the power of y (x ^ y) |
| `reverse(x: data) -> data` | - x |
| `sign(x: data) -> data` | Returns the sign of a number: +1 for positive, -1 for negative, and 0 for zero |
| `signed_power(x: data, y: data) -> data` | x raised to the power of y such that final result preserves sign of x |
| `sqrt(x: data) -> data` | Returns the non-negative square root of x |
| `subtract(x: data, y: data, ..., filter: flag = false) -> data` | Subtracts inputs left to right: x ? y ? … Supports two or more inputs |

## Cross Sectional

| Operator | What it does |
|---|---|
| `normalize(x: data, useStd: flag = false, limit: number = 0.0) -> data` | Centers a daily cross section by subtracting the market mean; optionally divide by the cross sectional standard deviation and clamp the result to [?limit, +limit]. NaNs are ignored in mean/std |
| `quantile(x: data, driver: text (gaussian\|cauchy\|uniform) = gaussian, sigma: number = 1.0) -> data` | Ranks and shifts a vector of Alpha values, then applies a chosen statistical distribution (gaussian, cauchy, or uniform) to reduce outliers |
| `rank(x: data, rate: number = 2) -> data` | Ranks the values of the input x among all instruments, returning numbers evenly spaced between 0.0 and 1.0. Useful for normalizing data and reducing the impact of outliers |
| `scale(x: data, scale: number = 1, longscale: number = 1, shortscale: number = 1) -> data` | Scales the input so that the sum of absolute values across all instruments equals a specified book size |
| `winsorize(x: data, std: number = 4) -> data` | Winsorize limits values in a data to within a specified number of standard deviations from the mean, reducing the impact of extreme outliers |
| `zscore(x: data) -> data` | Z-score is a numerical measurement that describes a value's relationship to the mean of a group of values |

## Group

| Operator | What it does |
|---|---|
| `group_backfill(x: data, group: group, d: window, std: number = 4.0) -> data` | Fills missing (NaN) values for instruments within the same group by calculating a winsorized mean of all non-NaN values over the past d days |
| `group_cartesian_product(g1: group, g2: group) -> group` | Merge two groups into one group |
| `group_count(x: data, group: group) -> data` | Gives the number of instruments in the same group (e.g |
| `group_mean(x: data, weight: data, group: group) -> data` | Calculates the harmonic mean of a data field within each specified group |
| `group_neutralize(x: data, group: group) -> data` | Neutralizes Alpha values within each specified group by subtracting the group mean from each value |
| `group_rank(x: data, group: group) -> data` | Ranks each element within its group based on the input field, assigning a value between 0.0 and 1.0. This helps compare items within the same group, such as stocks in the same industry |
| `group_scale(x: data, group: group) -> data` | Normalizes values within each group to a range between 0 and 1, making data comparable across different groups |
| `group_std_dev(x: data, group: group) -> data` | All elements in group equals to the standard deviation of the group |
| `group_sum(x: data, group: group) -> data` | Sum of x for all instruments in the same group |
| `group_zscore(x: data, group: group) -> data` | Calculates the Z-score of each value within its group, showing how far each value is from the group mean in terms of standard deviations |

## Logical

| Operator | What it does |
|---|---|
| `and(input1: data, input2: data) -> data` | Returns 1 ('true') if both inputs are 1 ('true') |
| `equal(input1: data, input2: data) -> data` | Returns 1 ('true') if input1 and input2 are the same |
| `greater(input1: data, input2: data) -> data` | Returns 1 ('true') if input1 is a larger than input2. Otherwise, returns 0 ('false') |
| `greater_equal(input1: data, input2: data) -> data` | Returns 1 ('true') if input1 is a larger or the same as input2. Otherwise, returns 0 ('false') |
| `if_else(input1: data, input2: data, input3: data) -> data` | The if_else operator returns one of two values based on a condition |
| `is_nan(input: data) -> data` | If (input == NaN) return 1 else return 0 |
| `less(input1: data, input2: data) -> data` | Returns 1 ('true') if input1 is a smaller than input2. Otherwise, returns 0 ('false') |
| `less_equal(input1: data, input2: data) -> data` | Returns 1 ('true') if input1 is a smaller or the same as input2. Otherwise, returns 0 ('false') |
| `not(x: data) -> data` | Returns the logical negation of x |
| `not_equal(input1: data, input2: data) -> data` | Returns 1 ('true') if input1 and input2 are different numbers |
| `or(input1: data, input2: data) -> data` | Returns 1 if either input is true (either input1 or input2 has a value of 1), otherwise it returns 0 |

## Time Series

| Operator | What it does |
|---|---|
| `days_from_last_change(x: data) -> data` | Calculates the number of days since the last change in the value of a given variable |
| `hump(x: data, hump: number = 0.01) -> data` | Limits amount and magnitude of changes in input (thus reducing turnover) |
| `kth_element(x: data, d: window, k: window, ignore: text = "NaN") -> data` | Returns the K-th value from a time series by looking back over a specified number of (‘d’) days, with the option to ignore certain values |
| `last_diff_value(x: data, d: window) -> data` | Returns the most recent value of x from the past d days that is different from the current value of x |
| `ts_arg_max(x: data, d: window) -> data` | Returns the number of days since the maximum value occurred in the last d days of a time series |
| `ts_arg_min(x: data, d: window) -> data` | Returns the number of days since the minimum value occurred in a time series over the past d days |
| `ts_av_diff(x: data, d: window) -> data` | Calculates the difference between a value and its mean over a specified period, ignoring NaN values in the mean calculation |
| `ts_backfill(x: data, lookback: window, k: window = 1) -> data` | Replaces missing (NaN) values in a time series with the most recent valid value from a specified lookback window, improving data coverage and reducing risk from missing data |
| `ts_corr(x: data, y: data, d: window) -> data` | Calculates the Pearson correlation between two variables, x and y, over the past d days, showing how closely they move together |
| `ts_count_nans(x: data, d: window) -> data` | Counts the number of missing (NaN) values in a data series over a specified number of days |
| `ts_covariance(y: data, x: data, d: window) -> data` | Calculates the covariance between two time-series variables, y and x, over the past d days |
| `ts_decay_linear(x: data, d: window, dense: flag = false) -> data` | Applies a linear decay to time-series data over a set number of days, smoothing the data by averaging recent values and reducing the impact of older or missing data |
| `ts_delay(x: data, d: window) -> data` | Returns the value of a variable x from d days ago |
| `ts_delta(x: data, d: window) -> data` | Calculates the difference between a value and its delayed version over a specified period |
| `ts_ir(x: data, d: window) -> data` | Return information ratio ts_mean(x, d) / ts_std_dev(x, d) |
| `ts_kurtosis(x: data, d: window) -> data` | Returns kurtosis of x for the last d days |
| `ts_max_diff(x: data, d: window) -> data` | Returns x - ts_max(x, d) |
| `ts_mean(x: data, d: window) -> data` | Calculates the simple average (mean) value of a variable x over the past d days |
| `ts_product(x: data, d: window) -> data` | Returns the product of the values of x over the past d days |
| `ts_quantile(x: data, d: window, driver: text (gaussian\|cauchy\|uniform) = "gaussian") -> data` | Calculates the ts_rank of the input and transforms it using the inverse cumulative distribution function (quantile function) of a specified probability distribution (default: Gaussian/normal) |
| `ts_rank(x: data, d: window, constant: number = 0) -> data` | Ranks the value of a variable for each instrument over a specified number of past days, returning the rank of the current value (optionally adjusted by a constant) |
| `ts_regression(y: data, x: data, d: window, lag: number = 0, rettype: number = 0) -> data` | Returns various parameters related to regression function |
| `ts_returns(x: data, d: window, mode: number = 1) -> data` | Returns the relative change in the x value |
| `ts_scale(x: data, d: window, constant: number = 0) -> data` | Scales a time series to a 0–1 range based on its minimum and maximum values over a specified period, with an optional constant shift |
| `ts_std_dev(x: data, d: window) -> data` | Calculates the standard deviation of a data series x over the past d days, measuring how much the values deviate from their mean during that period |
| `ts_step(n: number) -> data` | Returns a counter of days, incrementing by one each day |
| `ts_sum(x: data, d: window) -> data` | Sum values of x for the past d days |
| `ts_target_tvr_decay(x: data, lambda_min: number = 0, lambda_max: number = 1, target_tvr: number = 0.1) -> data` | Tune "ts_decay" to have a turnover equal to a certain target, with optimization weight range between lambda_min, lambda_max |
| `ts_target_tvr_hump(x: data, lambda_min: number = 0, lambda_max: number = 1, target_tvr: number = 0.1) -> data` | Tune "hump" to have a turnover equal to a certain target with optimization weight range between lambda_min, lambda_max |
| `ts_zscore(x: data, d: window) -> data` | Calculates the Z-score of a time series, showing how far today's value is from the recent average, measured in standard deviations |

## Transformational

| Operator | What it does |
|---|---|
| `bucket(x: data, range: text = "0, 1, 0.1", skipBoth: flag = false, NaNGroup: flag = false) -> group` | The bucket operator creates custom groups by dividing data into buckets (ranges) based on ranked values of any data field |
| `tail(x: data, lower: number = 0, upper: number = 0, newval: number = 0) -> data` | If (x > lower AND x < upper) return newval, else return x |
| `trade_when(x: data, y: data, z: data) -> data` | The trade_when operator changes Alpha values only when a specific condition is met, keeps previous values otherwise, and can close positions by assigning NaN under an exit condition |

## Vector

| Operator | What it does |
|---|---|
| `vec_avg(x: vector) -> data` | Calculates the mean (average) of all elements in a vector field for each instrument and date, converting vector data to a single matrix value |
| `vec_count(x: vector) -> data` | Number of elements in vector field x |
| `vec_max(x: vector) -> data` | Maximum value form vector field x |
| `vec_min(x: vector) -> data` | Minimum value form vector field x |
| `vec_range(x: vector) -> data` | Difference between maximum and minimum element in vector field x |
| `vec_stddev(x: vector) -> data` | Standard Deviation of vector field x |
| `vec_sum(x: vector) -> data` | Calculates the sum of all values in a vector field |
