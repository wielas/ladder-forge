"""Steps for tests/features/truncate.feature."""

from pytest_bdd import given, parsers, scenarios, then, when

from ladder_forge.text import truncate

scenarios("../features/truncate.feature")


@given(parsers.parse('the text "{text}"'), target_fixture="text")
def given_text(text):
    return text


@given(parsers.parse("the display limit is {limit:d}"), target_fixture="limit")
def given_limit(limit):
    return limit


@when("I truncate the text", target_fixture="outcome")
def when_truncate(text, limit):
    try:
        return {"text": truncate(text, limit)}
    except ValueError as exc:
        return {"error": exc}


@then(parsers.parse('the truncated text is "{expected}"'))
def then_truncated_text(outcome, expected):
    assert "error" not in outcome, f"unexpected error: {outcome.get('error')}"
    assert outcome["text"] == expected


@then("truncating raises ValueError")
def then_raises_value_error(outcome):
    assert isinstance(outcome.get("error"), ValueError), f"expected ValueError, got {outcome!r}"
