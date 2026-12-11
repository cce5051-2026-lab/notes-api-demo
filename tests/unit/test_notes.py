import pytest

from app.notes import MAX_TITLE, check_title


def test_spaces_are_removed():
    assert check_title("  Buy milk  ") == "Buy milk"


def test_empty_title_is_rejected():
    with pytest.raises(ValueError):
        check_title("   ")


def test_title_at_the_limit_is_allowed():
    title = "a" * MAX_TITLE
    assert check_title(title) == title


def test_title_over_the_limit_is_rejected():
    with pytest.raises(ValueError):
        check_title("a" * (MAX_TITLE + 1))
