import numpy as np
import pandas as pd
from panel import F
from regression import fit

def components(d):
    x = d[F].to_numpy()
    if len(x)<5 or not np.isfinite(x).all() or min(x.std(axis=0))<=0:
        raise ValueError("Invalid factors")
    s = np.linalg.svd((x-x.mean(axis=0))/x.std(axis=0),compute_uv=False)
    share = s**2/(s@s)
    return pd.DataFrame({"Component":range(1,5),"Share":share,
                         "Cumulative":share.cumsum()})

def bootstrap(d,seed=43,block=12,draws=200):
    n = len(d)
    if type(block) is not int or not 1 <= block <= n//2:
        raise ValueError("Invalid block")
    if type(draws) is not int or not 2 <= draws <= 1000:
        raise ValueError("Invalid draws")
    rng = np.random.default_rng(seed)
    rows = []
    for _ in range(draws):
        starts = rng.integers(n,size=((n+block-1)//block,1))
        ids = (starts+np.arange(block)).ravel()[:n]%n
        rows.append(fit(d.iloc[ids]).Estimate.to_numpy())
    out = pd.DataFrame(rows,columns=["Alpha"]+F)
    out.insert(0,"Draw",np.arange(1,draws+1))
    return out
