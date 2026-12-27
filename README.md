# Quantitative Factor Research

Can a linear model recover an exposure that changes halfway through a sample?

The experiment generates synthetic monthly excess returns with known exposures.
Use Python 3.12 or 3.14 in a virtual environment.
Run `python -m pip install -r requirements.txt` to install the dependencies.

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
