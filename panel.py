import numpy as np
import pandas as pd

F = ["Market", "Size", "Value", "Momentum"]

def panel(seed=42, months=240):
    if type(seed) is not int or not 0 <= seed <= 999999:
        raise ValueError("Invalid seed")
    if type(months) is not int or not 120 <= months <= 600:
        raise ValueError("Invalid length")
    rng = np.random.default_rng(seed)
    z = rng.normal(size=(months, 4))
    z[:,1] = .4*z[:,0] + np.sqrt(.84)*z[:,1]
    x = z*[.04,.025,.03,.035] + [.005,.001,.002,.003]
    beta = np.where(np.arange(months) < months//2, .7, 1.3)
    d = pd.DataFrame(x, columns=F)
    d.insert(0, "Month", np.arange(1,months+1))
    d["Truth"] = beta
    d["Response"] = (.001 + x[:,0]*beta + x[:,1:] @ [.4,-.2,.3]
                     + rng.normal(0,.012,months))
    return d
