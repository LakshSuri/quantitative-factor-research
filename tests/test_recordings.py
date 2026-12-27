import pytest
import pandas as pd
from PIL import Image
from experiments import ROOT,SPEC,study

@pytest.mark.parametrize("i",range(8))
def test_record(i):
    key = SPEC[i][1]
    d = pd.read_csv(ROOT/f"results/data/{key}.csv")
    pd.testing.assert_frame_equal(d,study(i),check_dtype=False,atol=1e-9)
    with Image.open(ROOT/f"results/figures/{key}.png") as im:
        assert im.size == (2000,1100)
        im.verify()
