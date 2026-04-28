"""Tests for the sanity module."""

from me714_project.sanity import add_one


def test_add_one() -> None:
    """add_one returns its input incremented by one."""
    assert add_one(2) == 3
