"""Steps for tests/features/stable_key.feature."""

from pytest_bdd import given, parsers, scenarios, then, when

from ladder_forge.key import stable_key

scenarios("../features/stable_key.feature")


@given(parsers.parse('the label "{label}"'), target_fixture="label")
def given_label(label):
    return label


@when("I derive its stable key", target_fixture="outcome")
def when_derive_stable_key(label):
    try:
        return {"key": stable_key(label)}
    except ValueError as exc:
        return {"error": exc}


@then(parsers.parse('it is "{expected}"'))
def then_stable_key(outcome, expected):
    assert "error" not in outcome, f"unexpected error: {outcome.get('error')}"
    assert outcome["key"] == expected


@then("it raises ValueError")
def then_raises(outcome):
    assert isinstance(outcome.get("error"), ValueError), f"expected ValueError, got {outcome!r}"
