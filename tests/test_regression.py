import pytest
import numpy as np
from panel import panel,F
from regression import fit,attribution

@pytest.mark.parametrize("seed",range(6))
def test_fit(seed):
    d = panel(seed)
    a = attribution(d)
    np.testing.assert_allclose(a[F].sum(axis=1)+a.Alpha+a.Residual,a.Actual)
    assert abs(a.Residual.mean()) < 1e-12
    x = np.column_stack((np.ones(len(d)), d[F]))
    inv = np.linalg.inv(x.T@x)
    meat = x.T @ np.diag(a.Residual**2) @ x
    ref = inv @ meat @ inv * len(d)/(len(d)-5)
    np.testing.assert_allclose(fit(d).HC1**2,np.diag(ref))
    d["Response"] = .001+d[F].to_numpy() @ [.7,.4,-.2,.3]
    np.testing.assert_allclose(fit(d).Estimate,[.001,.7,.4,-.2,.3],atol=1e-12)

@pytest.mark.parametrize("bad",[np.inf,np.nan,0])
def test_invalid(bad):
    with pytest.raises(ValueError):
        fit(panel().assign(Size=bad))
