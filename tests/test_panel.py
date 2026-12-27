import pytest
from panel import panel

@pytest.mark.parametrize("n", [120,241,600])
def test_panel(n):
    d = panel(1,n)
    assert d.equals(panel(1,n))
    assert not d.equals(panel(2,n))
    assert d.Truth.eq(.7).sum() == n//2
    assert d.Month.iloc[-1] == n

@pytest.mark.parametrize("bad", [-1,1.5,True,1000000])
def test_seed(bad):
    with pytest.raises(ValueError):
        panel(bad)

@pytest.mark.parametrize("bad", [119,601,False,200.5])
def test_length(bad):
    with pytest.raises(ValueError):
        panel(months=bad)
