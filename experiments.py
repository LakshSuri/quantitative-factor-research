from pathlib import Path
from panel import panel,F
from regression import fit,attribution
from rolling import evaluate
from diagnostics import components,bootstrap

ROOT = Path(__file__).resolve().parent
SPEC = [
    ("Overview","panel",["Response","Market"],"Monthly return","Compare synthetic returns with the market factor."),
    ("Factor Exposures","exposures",["Estimate"],"Coefficient","Alpha is monthly. Slopes are sensitivities. HC1 gives robust standard errors."),
    ("Attribution","attribution",F,"Contribution","Each line is a return times its full-sample slope."),
    ("Rolling Beta","rolling",["Estimated","Truth"],"Market beta","Watch how the estimate lags the shift at month 121."),
    ("Forecast Evaluation","forecast",["MeanRMSE","ZeroRMSE"],"Expanding RMSE","Compare trailing mean and zero forecasts. Lower error is better."),
    ("Principal Components","components",["Share","Cumulative"],"Variance share","Factors are standardized before decomposition."),
    ("Block Bootstrap","bootstrap",["Market"],"Market beta","Each bar represents one fit on resampled blocks of months."),
    ("Residuals","residuals",["Residual"],"Residual","Inspect what the constant slopes miss.")
]

def study(i,seed=42,window=60,block=12):
    d = panel(seed)
    if i == 0:
        return d
    if i == 1:
        return fit(d)
    if i == 2:
        return attribution(d)
    if i == 3:
        return evaluate(d,window)[["Month","Estimated","Truth"]]
    if i == 4:
        return evaluate(d,window).drop(columns=["Estimated","Truth"])
    if i == 5:
        return components(d)
    if i == 6:
        return bootstrap(d,seed+1,block)
    if i == 7:
        return attribution(d)[["Month","Residual"]]
    raise ValueError("Unknown study")

if __name__ == "__main__":
    folder = ROOT/"results/data"
    folder.mkdir(parents=True,exist_ok=True)
    for i,(_,key,*_) in enumerate(SPEC):
        study(i).to_csv(folder/(key+".csv"),index=False,float_format="%.12g")
