"""Steps for tests/features/slug.feature."""

import pytest
from pytest_bdd import given, parsers, scenarios, then, when

from ladder_forge.slug import slugify

scenarios("../features/slug.feature")


@given(parsers.parse('the title "{title}"'), target_fixture="title")
def given_title(title):
    return title


@when("I slugify it", target_fixture="outcome")
def when_slugify(title):
    try:
        return {"slug": slugify(title)}
    except ValueError as exc:
        return {"error": exc}


@then(parsers.parse('the slug is "{expected}"'))
def then_slug(outcome, expected):
    assert "error" not in outcome, f"unexpected error: {outcome.get('error')}"
    assert outcome["slug"] == expected


@then("it raises ValueError")
def then_raises(outcome):
    assert isinstance(outcome.get("error"), ValueError), f"expected ValueError, got {outcome!r}"


def test_slugify_rejects_empty_input():
    with pytest.raises(ValueError):
        slugify("   ")
