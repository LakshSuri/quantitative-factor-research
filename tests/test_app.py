from streamlit.testing.v1 import AppTest
from experiments import ROOT,SPEC
import pytest

@pytest.mark.parametrize("i",range(8))
def test_workspace(i):
    app = AppTest.from_file(str(ROOT/"app.py"),default_timeout=40).run()
    app.radio[0].set_value(SPEC[i][0]).run()
    assert not app.exception
    assert len(app.dataframe) == 1
    assert len(app.get("plotly_chart")) == 1

@pytest.mark.parametrize("i",[3,4])
def test_training(i):
    app = AppTest.from_file(str(ROOT/"app.py"),default_timeout=40).run()
    app.radio[0].set_value(SPEC[i][0]).run()
    app.select_slider[0].set_value(90).run()
    assert len(app.dataframe[0].value) == 150

def test_bootstrap_control():
    app = AppTest.from_file(str(ROOT/"app.py"),default_timeout=40).run()
    app.radio[0].set_value("Block Bootstrap").run()
    before = app.dataframe[0].value
    app.select_slider[0].set_value(3).run()
    assert not app.exception
    assert not app.dataframe[0].value.equals(before)
