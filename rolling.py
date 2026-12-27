import numpy as np
import pandas as pd
from panel import F
from regression import fit

def evaluate(d, window=60):
    if type(window) is not int or not 12 <= window < len(d):
        raise ValueError("Invalid training window")
    if not np.all(np.diff(d.Month)==1) or not np.isfinite(d.Response).all():
        raise ValueError("Invalid monthly series")
    rows = []
    for i in range(window,len(d)):
        train = d.iloc[i-window:i]
        b = fit(train).Estimate.to_numpy()
        forecast = b[0] + train[F].mean().to_numpy() @ b[1:]
        rows.append([int(d.Month.iloc[i]),b[1],d.Truth.iloc[i],
                     forecast,d.Response.iloc[i]])
    out = pd.DataFrame(rows,columns=["Month","Estimated","Truth","Forecast","Actual"])
    out["MeanRMSE"] = np.sqrt((out.Actual-out.Forecast).pow(2).expanding().mean())
    out["ZeroRMSE"] = np.sqrt(out.Actual.pow(2).expanding().mean())
    return out
