import re
from pathlib import Path
import pytest

@pytest.mark.parametrize("file",["README.md","research/technical_report.md"])
def test_links(file):
    p = Path(file)
    links = re.findall(r"\]\(([^)]+)\)",p.read_text())
    assert links
    for link in links:
        if not link.startswith(("https://","#")):
            assert (p.parent/link.split("#")[0]).exists(), link
