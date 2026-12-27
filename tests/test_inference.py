import numpy as np
import pytest

from panel import panel,F
from inference import analyze


@pytest.mark.parametrize("lag",[1,3,6,12,24])
def test_hac(lag):
    d = panel()
    a = analyze(d,lag)

    x = np.column_stack([
        np.ones(len(d)),
        d[F]
    ])

    p = np.linalg.inv(x.T@x)@x.T

    e = d.Response.to_numpy()-x@(
        p@d.Response.to_numpy()
    )

    j = np.arange(len(d))

    w = np.maximum(
        0,
        1-abs(j[:,None]-j)/(lag+1)
    )

    ref = (p*e)@w@(p*e).T*240/235

    np.testing.assert_allclose(
        a["inference"].HAC**2,
        np.diag(ref)
    )

    assert a["serial"].Q.is_monotonic_increasing

    assert a["serial"].ACF.iloc[0] == pytest.approx(
        e[:-1]@e[1:]/(e@e)
    )


@pytest.mark.parametrize("seed",[0,1,42,999999])
def test_overlap(seed):
    d = panel(seed)
    a = analyze(d)

    for i,f in enumerate(F):
        x = np.column_stack([
            np.ones(len(d)),
            d[F].drop(columns=f)
        ])

        y = d[f].to_numpy()

        err = y-x@np.linalg.lstsq(
            x,y,rcond=None
        )[0]

        assert a["vif"].VIF[i] == pytest.approx(
            y.var()/err.var()
        )


@pytest.mark.parametrize("s",[30,60,120,175,210])
def test_break(s):
    d = panel()

    d["Response"] = d.Market*np.where(
        d.Month<=s,.7,1.3
    )

    a = analyze(d,split=s)

    assert (
        a["breaks"].nlargest(
            1,"RSSReduction"
        ).FirstMonth.iloc[0] == s+1
    )

    np.testing.assert_allclose(
        a["chosen"].iloc[0],
        [s+1,.7,1.3,1]
    )


@pytest.mark.parametrize(
    "lag,split",
    [
        (0,120),
        (240,120),
        (True,120),
        (6,9),
        (6,231),
        (6,2.5)
    ]
)
def test_invalid(lag,split):
    with pytest.raises(ValueError):
        analyze(panel(),lag,split)
