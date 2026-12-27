import pytest
import numpy as np
from panel import panel,F
from diagnostics import components,bootstrap

@pytest.mark.parametrize("seed",range(5))
def test_pca(seed):
    d = panel(seed)
    a = components(d)
    assert a.Share.is_monotonic_decreasing
    assert a.Cumulative.iloc[-1] == pytest.approx(1)
    ref = np.linalg.eigvalsh(d[F].corr())[::-1]/4
    np.testing.assert_allclose(a.Share,ref)
    np.testing.assert_allclose(components(d.assign(Size=3*d.Size)).Share,ref)

@pytest.mark.parametrize("block",[1,6,12,24])
def test_blocks(block):
    a = bootstrap(panel(),8,block,8)
    assert a.equals(bootstrap(panel(),8,block,8))
    assert not a.equals(bootstrap(panel(),9,block,8))
    assert a.Market.std()>0

@pytest.mark.parametrize("bad",[0,121,-1,1.5])
def test_bad_block(bad):
    with pytest.raises(ValueError):
        bootstrap(panel(),block=bad)
