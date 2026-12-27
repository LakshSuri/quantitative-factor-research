"""Robust inference and structural stability diagnostics."""

import numpy as np
import pandas as pd
from scipy.stats import norm, chi2

from panel import F


def analyze(d, lag=6, split=120):
    x = np.column_stack([np.ones(len(d)), d[F]])
    y = d.Response.to_numpy()

    n, k = x.shape

    if type(lag) is not int or not 1 <= lag < n:
        raise ValueError("Invalid lag")

    if type(split) is not int or not 2*k <= split <= n-2*k:
        raise ValueError("Insufficient observations")

    if not np.isfinite(x).all() or not np.isfinite(y).all():
        raise ValueError("Nonfinite sample")

    if not np.all(np.diff(d.Month)==1):
        raise ValueError("Months must be consecutive")

    if any(
        np.linalg.matrix_rank(a)<k
        for a in (x[:split],x[split:])
    ):
        raise ValueError("Rank deficient")

    pinv = np.linalg.pinv(x)
    b = pinv @ y
    e = y-x@b

    if np.linalg.norm(e) <= 1e-12*max(1,np.linalg.norm(y)):
        raise ValueError("Degenerate residuals")

    u = pinv*e

    var = (u*u).sum(axis=1)

    ac = []

    for j in range(1,lag+1):
        var += (
            2*(1-j/(lag+1))
            *(u[:,j:]*u[:,:-j]).sum(axis=1)
        )

        ac.append(
            e[j:]@e[:-j]/(e@e)
        )

    se = np.sqrt(var*n/(n-k))

    inference = pd.DataFrame(
        dict(
            Term=["Alpha"]+F,
            Estimate=b,
            HAC=se,
            P=2*norm.sf(abs(b/se)),
            Low=b-1.96*se,
            High=b+1.96*se
        )
    )

    lags = np.arange(1,lag+1)

    q = n*(n+2)*np.cumsum(
        np.square(ac)/(n-lags)
    )

    serial = pd.DataFrame(
        dict(
            Lag=lags,
            ACF=ac,
            Q=q,
            P=chi2.sf(q,lags)
        )
    )

    corr = d[F].corr()

    vif = pd.DataFrame(
        dict(
            Factor=F,
            VIF=np.diag(np.linalg.inv(corr))
        )
    )

    def segment(a,t):
        c = np.linalg.lstsq(
            a,t,rcond=None
        )[0]

        return c[1], np.sum((t-a@c)**2)

    rows = []

    for i in range(2*k,n-2*k+1):
        left,r = segment(x[:i],y[:i])
        right,s = segment(x[i:],y[i:])

        rows.append([
            int(d.Month.iloc[i]),
            left,
            right,
            1-(r+s)/(e@e)
        ])

    breaks = pd.DataFrame(
        rows,
        columns=[
            "FirstMonth",
            "Before",
            "After",
            "RSSReduction"
        ]
    )

    return dict(
        inference=inference,
        serial=serial,
        correlation=corr.reset_index(names="Factor"),
        vif=vif,
        breaks=breaks,
        chosen=breaks.iloc[
            [split-2*k]
        ].reset_index(drop=True)
    )
