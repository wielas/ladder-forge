"""Steps for tests/features/branch_name.feature."""

from pytest_bdd import given, parsers, scenarios, then, when

from ladder_forge.slug import branch_name

scenarios("../features/branch_name.feature")


@given(
    parsers.parse('the chunk id "{chunk_id}" and the title "{title}"'),
    target_fixture="branch_inputs",
)
def given_chunk_id_and_title(chunk_id, title):
    return {"chunk_id": chunk_id, "title": title}


@when("I build the branch name", target_fixture="outcome")
def when_build_branch_name(branch_inputs):
    try:
        return {"slug": branch_name(branch_inputs["chunk_id"], branch_inputs["title"])}
    except ValueError as exc:
        return {"error": exc}


@then(parsers.parse('it is "{expected}"'))
def then_branch_name(outcome, expected):
    assert "error" not in outcome, f"unexpected error: {outcome.get('error')}"
    assert outcome["slug"] == expected


@then("it raises ValueError")
def then_raises(outcome):
    assert isinstance(outcome.get("error"), ValueError), f"expected ValueError, got {outcome!r}"
