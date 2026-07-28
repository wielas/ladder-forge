"""Steps for tests/features/qualified_key.feature."""

from pytest_bdd import given, parsers, scenarios, then, when

from ladder_forge.qualified import qualified_key

scenarios("../features/qualified_key.feature")


@given(
    parsers.parse('namespace "{namespace}" and label "{label}"'),
    target_fixture="qualified_inputs",
)
def given_namespace_and_label(namespace, label):
    return {"namespace": namespace, "label": label}


@when("I derive a qualified key", target_fixture="outcome")
def when_derive_qualified_key(qualified_inputs):
    try:
        return {
            "key": qualified_key(
                qualified_inputs["namespace"],
                qualified_inputs["label"],
            )
        }
    except ValueError as exc:
        return {"error": exc}


@then(parsers.parse('it is "{expected}"'))
def then_qualified_key(outcome, expected):
    assert "error" not in outcome, f"unexpected error: {outcome.get('error')}"
    assert outcome["key"] == expected


@then("it raises ValueError")
def then_raises(outcome):
    assert isinstance(outcome.get("error"), ValueError), f"expected ValueError, got {outcome!r}"
