import pandas as pd
import pytest

from diagnostic_study import generate,OUTPUT


@pytest.mark.parametrize(
    "name",
    [
        "inference",
        "serial",
        "correlation",
        "vif",
        "breaks",
        "chosen"
    ]
)
def test_reproduction(tmp_path,name):
    generate(tmp_path)

    filename = f"diagnostic_{name}.csv"

    recorded = pd.read_csv(OUTPUT / filename)
    regenerated = pd.read_csv(tmp_path / filename)

    pd.testing.assert_frame_equal(
        recorded,
        regenerated,
        check_dtype=False,
        atol=1e-9
    )


def test_record_count(tmp_path):
    paths = generate(tmp_path)

    assert len(paths) == 6

    for path in paths:
        assert path.exists()
        assert path.stat().st_size > 0
