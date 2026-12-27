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
