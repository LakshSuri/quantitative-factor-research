# Quantitative Factor Research

[Overview](../README.md) · [Data](../results/data) · [Figures](../results/figures)

## Does a constant exposure conceal a change?

The synthetic response has 240 monthly observations. Market exposure
switches from 0.7 to 1.3 in month 121. The other slopes stay fixed.
This design makes the underlying change observable for validation.

## Data generation

Seed 42 generates Gaussian factors with the following monthly parameters.

| Factor | Mean | Standard deviation | Exposure |
|---|---:|---:|---:|
| Market | 0.5% | 4% | 0.7 then 1.3 |
| Size | 0.1% | 2.5% | 0.4 |
| Value | 0.2% | 3% | −0.2 |
| Momentum | 0.3% | 3.5% | 0.3 |

Market and Size have population correlation 0.4. Other factor pairs
have zero population correlation. The intercept is 0.1% per month.
Independent noise has standard deviation 1.2%.

## Estimation and attribution

Ordinary least squares fits a constant intercept and four slopes.
The design excludes both month and the known exposure. The HC1
covariance estimate weights each observation by its squared residual
and applies the degrees-of-freedom correction n/(n−5). It allows
heteroskedasticity but does not correct for serial dependence.

The fitted market slope is 1.0152 with an HC1 standard error of 0.0406.
This pooled slope describes neither regime well. Each fitted monthly
contribution is a factor return multiplied by its estimated slope.
Adding all four contributions, the intercept and the residual recovers
the observed response.

![Monthly contributions](../results/figures/attribution.png)

## Rolling estimates

Each estimate uses the preceding 60 months. At month 121 the training
window contains no observations from the new regime. Month 181 is the
first evaluation with a full window from that regime. The final estimate
is 1.2569 against a true exposure of 1.3.

![Rolling beta](../results/figures/rolling.png)

## Forecast comparison

At each origin, inserting the training factor means into the fitted
equation yields the historical response mean by the OLS normal equations.
The current month's realized factors are excluded.

Across 180 forecasts the trailing mean has RMSE 5.3935%, versus
5.3572% for zero. Tracking exposure and predicting returns are different
tasks. This run shows no improvement over the zero benchmark.

![Forecast errors](../results/figures/forecast.png)

## Dependence and uncertainty

The leading principal component explains 35.22% of standardized factor
variance. This statistic describes the factor matrix alone.

The bootstrap uses seed 43 and 200 resamples. It draws 12-month blocks
with replacement, wrapping at the sample boundary. Each resample keeps
the response paired with all factors. The break violates stationarity,
so the spread illustrates sensitivity to block selection. It does not
establish confidence interval coverage.

## Limits

These factor names describe simulated series. No historical returns,
transaction costs or investable portfolios enter the experiment.
Only one baseline seed and one break are reported. Changing the window
also changes which months are scored, so compare windows over common
dates before drawing conclusions.

## Robust statistical inference

The baseline regression is extended with Newey–West standard
errors using a Bartlett kernel and six monthly lags.

The estimator combines contemporaneous score products with
weighted lagged cross-products. A finite-sample correction
accounts for the five estimated regression parameters.

| Parameter | Estimate | HAC standard error |
|---|---:|---:|
| Alpha | 0.000633 | 0.001038 |
| Market | 1.015238 | 0.063863 |
| Size | 0.363779 | 0.048673 |
| Value | −0.241575 | 0.026954 |
| Momentum | 0.296143 | 0.030915 |

The market coefficient has a larger estimated standard error
under this specification than under HC1.

The application reports approximate two-sided probabilities
and normal-reference 95% confidence limits. Their interpretation
is constrained by the deliberately changing market exposure.

[Inference results](../results/data/diagnostic_inference.csv)

## Multicollinearity

Variance inflation factors measure the extent to which each
factor can be explained by the remaining factors.

The calculation uses the diagonal elements of the inverse
factor correlation matrix. Independent regressions of each
factor against the remaining factors provide a numerical check.

| Factor | Variance inflation factor |
|---|---:|
| Market | 1.2146 |
| Size | 1.2035 |
| Value | 1.0833 |
| Momentum | 1.0964 |

The largest observed pairwise correlation in absolute value
among different factors is approximately 0.4034 between
Market and Size.

The recorded sample exhibits relatively limited linear
redundancy among the four explanatory variables.

[Correlation matrix](../results/data/diagnostic_correlation.csv)

[Variance inflation factors](../results/data/diagnostic_vif.csv)

## Residual dependence

Residual autocorrelations are calculated using the full-sample
residual sum of squares as the denominator.

The first-order residual autocorrelation is approximately
0.0854. The corresponding one-lag Ljung–Box statistic is
approximately 1.7712.

The application provides cumulative diagnostics across
configurable lag lengths. Reference probabilities use an
asymptotic chi-square approximation.

Residual testing has limited power in finite samples.
A large probability does not establish independence.

[Residual diagnostics](../results/data/diagnostic_serial.csv)

## Structural stability

The structural break experiment considers candidate divisions
of the synthetic sample. Each candidate requires at least
ten observations on both sides.

For each division, two separate regression models are fitted.
Their combined residual sum of squares is compared with that
of the pooled regression.

The experiment evaluates 221 candidate divisions.

| Quantity | Result |
|---|---:|
| Simulated first month of new regime | 121 |
| Best-fitting first month | 118 |
| Absolute dating error | 3 months |
| Estimated early exposure at true split | 0.7335 |
| Estimated late exposure at true split | 1.3085 |
| Residual reduction at true split | 50.46% |
| Maximum residual reduction | 52.27% |

The three-month difference illustrates sampling uncertainty
in estimating a structural change.

The scan uses the entire sample and is retrospective.
Selecting the minimum residual sum of squares across many
possible dates introduces selection effects. The reported
improvement is descriptive and does not constitute a formal
break significance test.

[Structural break scan](../results/data/diagnostic_breaks.csv)

[Baseline split](../results/data/diagnostic_chosen.csv)

## Statistical references

- Newey, W. K. and West, K. D. (1987).
  A Simple, Positive Semi-Definite, Heteroskedasticity and
  Autocorrelation Consistent Covariance Matrix.
  Econometrica, 55(3), 703–708.
- Ljung, G. M. and Box, G. E. P. (1978).
  On a Measure of Lack of Fit in Time Series Models.
  Biometrika, 65(2), 297–303.
- White, H. (1980).
  A Heteroskedasticity-Consistent Covariance Matrix Estimator
  and a Direct Test for Heteroskedasticity.
  Econometrica, 48(4), 817–838.
