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
