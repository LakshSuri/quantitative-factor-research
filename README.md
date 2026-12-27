# Quantitative Factor Research

**[Coding Journey — Portfolio Hub](https://lakshsuri.github.io/coding-journey/#projects) · [Live Application](https://quantitative-factor-research-lab.streamlit.app/) · [Technical Report](research/technical_report.md) · [Research Datasets](results/data) · [Research Figures](results/figures)**

Can a linear model recover an exposure that changes halfway through a sample?

The experiment generates synthetic monthly excess returns with known exposures.
Use Python 3.12 or 3.14 in a virtual environment.
Run `python -m pip install -r requirements.txt` to install the dependencies.

## Research infrastructure

| Component | Recorded scope |
|---|---:|
| Interactive workspaces | 8 |
| Automated tests | 94 |
| Experimental datasets | 14 |
| Research figures | 8 |
| Synthetic monthly observations | 240 |
| Explanatory factors | 4 |
| Bootstrap replicates | 200 |
| Structural break candidates | 221 |
| Out-of-sample forecasts | 180 |

## Estimation

`panel.py` generates four factors. `regression.py` estimates exposures
and signed contributions. `rolling.py` fits trailing windows.
Using training-period factor averages with an intercept reproduces
the training response mean. We compare that forecast with zero.

Run `python -m pytest -q` to check the implementation.

## Interactive laboratory

Run `python -m streamlit run app.py`. Use the sidebar to switch between
eight workspaces. Change the seed for a fresh sample, the training window
for rolling estimates or the block length for resampling.

The chart and table follow the controls. The baseline expander always
uses the recorded experiment.

## Results

The pooled market slope is 1.0152. The final 60-month estimate reaches
1.2569 after a shift to 1.3. The historical mean forecast has slightly
higher error than the zero forecast on this sample.

![Rolling exposure](results/figures/rolling.png)

[Technical report](research/technical_report.md) · [Data](results/data) · [Figures](results/figures)

## Reproduction

Run `python experiments.py` followed by `python figures.py` from the
repository root to regenerate eight tables and eight figures.
Run `python -m pytest -q` to compare the tables with fresh calculations.

## License

[MIT](LICENSE). The [bundled font](static/barlow-condensed-LICENSE.txt)
retains its own license.

## Statistical diagnostics

The Factor Exposures workspace includes an advanced diagnostics
panel with configurable lag lengths and structural break dates.

| Method | Research objective |
|---|---|
| Ordinary least squares | Estimate factor sensitivities |
| HC1 covariance | Account for unequal residual variance |
| Newey–West covariance | Examine dependence-adjusted uncertainty |
| Variance inflation factors | Measure factor redundancy |
| Principal components | Examine common variation |
| Ljung–Box statistics | Investigate residual dependence |
| Structural break scan | Evaluate coefficient stability |
| Circular block bootstrap | Examine sampling sensitivity |

## Additional research findings

The baseline experiment reveals a difference between pooled
and time-varying exposure estimates.

The structural stability experiment examines 221 candidate
break dates and identifies month 118 as the best-fitting
start of the second regime. The simulated change occurs
at month 121.

The fitted market exposure increases from approximately
0.7335 to 1.3085 when the sample is divided at the known
change date.

The results are specific to the synthetic data-generating
process and recorded random seed.

## Diagnostic datasets

- [Robust inference](results/data/diagnostic_inference.csv)
- [Factor correlations](results/data/diagnostic_correlation.csv)
- [Variance inflation factors](results/data/diagnostic_vif.csv)
- [Residual dependence](results/data/diagnostic_serial.csv)
- [Structural stability](results/data/diagnostic_breaks.csv)
- [Selected break](results/data/diagnostic_chosen.csv)

## Repository architecture

| Module | Responsibility |
|---|---|
| panel.py | Synthetic observations |
| regression.py | Factor estimation and attribution |
| rolling.py | Historical evaluation |
| diagnostics.py | Principal components and bootstrap |
| inference.py | Robust inference and structural stability |
| experiments.py | Baseline research datasets |
| diagnostic_study.py | Statistical experiments |
| figures.py | Recorded research visualizations |
| dashboard.py | Shared interface components |
| diagnostics_view.py | Interactive statistical diagnostics |
| app.py | Application navigation and execution |

## Reproduce statistical experiments

Run `python diagnostic_study.py` to regenerate the six
additional statistical datasets.

Run `python -m pytest -q` to validate numerical calculations,
dataset reproducibility, application behavior and documentation.

## Research limitations

All observations are synthetic. Statistical estimates depend
on the specified model, window length and simulation parameters.

The structural break analysis is retrospective. Forecast
comparisons use preceding observations only.

The project is intended for statistical education and
computational research.
