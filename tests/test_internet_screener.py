from conftest import run_notebook

NB = "internet_usage_screener.ipynb"
ADDICT = "You are an INTERNET ADDICT"
CONTROL = "Control your Internet usage. You might become an ADDICT"


def test_light_use():
    out = run_notebook(NB, ["90"])
    assert "Keep up the good habit" in out
    assert "Y/N" not in out


def test_just_under_two_hours():
    assert "Keep up the good habit" in run_notebook(NB, ["119"])


def test_two_hours_three_yes():
    out = run_notebook(NB, ["120", "Y", "Y", "Y", "N", "N"])
    assert "You might be addicted to the Net" in out
    assert ADDICT in out


def test_two_yes_only():
    out = run_notebook(NB, ["120", "Y", "Y", "N", "N", "N"])
    assert CONTROL in out
    assert ADDICT not in out


def test_lowercase_answers():
    assert ADDICT in run_notebook(NB, ["200", "y", "y", "y", "n", "n"])
