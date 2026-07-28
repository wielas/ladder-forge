"""Steps for tests/features/canonical_slug.feature."""

from pytest_bdd import given, parsers, scenarios, then, when

from ladder_forge.validation import is_canonical_slug

scenarios("../features/canonical_slug.feature")


@given(parsers.parse('the slug candidate "{value}"'), target_fixture="slug_candidate")
def given_slug_candidate(value):
    return value


@when(
    "I validate whether the candidate is canonical",
    target_fixture="is_canonical",
)
def when_validate_canonical_slug(slug_candidate):
    return is_canonical_slug(slug_candidate)


@then("the candidate is canonical")
def then_candidate_is_canonical(is_canonical):
    assert is_canonical is True


@then("the candidate is not canonical")
def then_candidate_is_not_canonical(is_canonical):
    assert is_canonical is False
