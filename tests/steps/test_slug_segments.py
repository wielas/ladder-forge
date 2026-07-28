"""Steps for tests/features/slug_segments.feature."""

from pytest_bdd import given, parsers, scenarios, then, when

from ladder_forge.segments import slug_segments

scenarios("../features/slug_segments.feature")


@given(parsers.parse('the value "{value}"'), target_fixture="value")
def given_value(value):
    return value


@when("I split it into slug segments", target_fixture="outcome")
def when_split_slug_segments(value):
    try:
        return {"segments": slug_segments(value)}
    except ValueError as exc:
        return {"error": exc}


@then(parsers.parse("the segments are ({expected})"))
def then_segments(outcome, expected):
    assert "error" not in outcome, f"unexpected error: {outcome.get('error')}"
    assert outcome["segments"] == tuple(segment.strip() for segment in expected.split(","))


@then("it raises ValueError")
def then_raises(outcome):
    assert isinstance(outcome.get("error"), ValueError), f"expected ValueError, got {outcome!r}"
