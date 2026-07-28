"""Steps for tests/features/normalize_label.feature."""

from pytest_bdd import given, parsers, scenarios, then, when

from ladder_forge.label import normalize_label

scenarios("../features/normalize_label.feature")


@given(parsers.parse('the label "{label}"'), target_fixture="label")
def given_label(label):
    return label


@when("I normalize the label", target_fixture="normalized")
def when_normalize_label(label):
    return normalize_label(label)


@then(parsers.parse('the normalized label is "{expected}"'))
def then_normalized_label(normalized, expected):
    assert normalized == expected, f"expected {expected!r}, got {normalized!r}"
