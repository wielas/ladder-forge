"""Steps for tests/features/unique_slug.feature."""

import re

from pytest_bdd import given, parsers, scenarios, then, when

from ladder_forge.slug import unique_slug

scenarios("../features/unique_slug.feature")


@given("no existing slugs", target_fixture="existing")
def given_no_existing_slugs():
    return set()


@given(parsers.parse("existing slugs {slugs}"), target_fixture="existing")
def given_existing_slugs(slugs):
    return set(re.findall(r'"([^"]+)"', slugs))


@when(parsers.parse('I make a unique slug for "{title}"'), target_fixture="outcome")
def when_make_unique_slug(title, existing):
    try:
        return {"slug": unique_slug(title, existing)}
    except ValueError as exc:
        return {"error": exc}


@then(parsers.parse('it is "{expected}"'))
def then_unique_slug(outcome, expected):
    assert "error" not in outcome, f"unexpected error: {outcome.get('error')}"
    assert outcome["slug"] == expected


@then("it raises ValueError")
def then_raises(outcome):
    assert isinstance(outcome.get("error"), ValueError), f"expected ValueError, got {outcome!r}"
