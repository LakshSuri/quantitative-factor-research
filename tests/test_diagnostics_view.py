from streamlit.testing.v1 import AppTest

from experiments import ROOT


def workspace():
    app = AppTest.from_file(
        str(ROOT/"app.py"),
        default_timeout=40
    ).run()

    app.radio[0].set_value(
        "Factor Exposures"
    ).run()

    app.checkbox(
        key="advanced_diagnostics"
    ).check().run()

    assert not app.exception

    return app


def test_expanded_workspace():
    app = workspace()

    assert len(app.dataframe) == 5
    assert len(app.get("plotly_chart")) == 3


def test_lag_control():
    app = workspace()

    app.slider[0].set_value(12).run()

    assert not app.exception
    assert len(app.dataframe[3].value) == 12


def test_split_control():
    app = workspace()

    app.slider[1].set_value(150).run()

    assert not app.exception

    assert (
        int(app.dataframe[4].value.FirstMonth.iloc[0])
        == 150
    )


def test_hide_diagnostics():
    app = workspace()

    app.checkbox(
        key="advanced_diagnostics"
    ).uncheck().run()

    assert not app.exception
    assert len(app.dataframe) == 1
