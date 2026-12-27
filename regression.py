import numpy as np
import pandas as pd
from panel import F

def fit(d):
    a = np.column_stack((np.ones(len(d)), d[F]))
    y = d.Response.to_numpy()
    n,k = a.shape
    if n <= k or not np.isfinite(a).all() or not np.isfinite(y).all():
        raise ValueError("Invalid regression sample")
    b, _, rank, _ = np.linalg.lstsq(a,y,rcond=None)
    if rank < k:
        raise ValueError("Collinear factors")
    e = y - a @ b
    influence = np.linalg.pinv(a) * e
    se = np.sqrt((influence**2).sum(axis=1)*n/(n-k))
    return pd.DataFrame({"Term":["Alpha"]+F,"Estimate":b,"HC1":se})

def attribution(d):
    b = fit(d).Estimate.to_numpy()
    out = d[F]*b[1:]
    out.insert(0,"Month",d.Month)
    out["Alpha"] = b[0]
    out["Fitted"] = b[0] + out[F].sum(axis=1)
    out["Actual"] = d.Response
    out["Residual"] = d.Response-out.Fitted
    return out
