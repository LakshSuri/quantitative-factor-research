import numpy as np
import pytest
from panel import panel
from rolling import evaluate

@pytest.mark.parametrize("w",[24,36,60,90,120])
def test_prior_only(w):
    d = panel().head(w+3).copy()
    r = evaluate(d,w)
    assert r.Month.tolist() == [w+1,w+2,w+3]
    assert r.Forecast[0] == pytest.approx(d.Response[:w].mean())
    d.loc[w:,"Response"] += 2
    d.loc[w:,"Market"] -= 3
    assert evaluate(d,w).Forecast[0] == r.Forecast[0]
    assert r.ZeroRMSE.iloc[-1] == pytest.approx(np.sqrt(np.mean(r.Actual**2)))

@pytest.mark.parametrize("w",[11,240,2.5,True])
def test_invalid(w):
    with pytest.raises(ValueError):
        evaluate(panel(),w)
