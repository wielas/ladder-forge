Feature: Canonical slug validation
  Values are canonical slugs when slugifying them leaves them unchanged.

  Scenario: a canonical slug is accepted
    Given the slug candidate "forge-probe"
    When I validate whether the candidate is canonical
    Then the candidate is canonical

  Scenario: a human-readable title is rejected
    Given the slug candidate "Forge Probe"
    When I validate whether the candidate is canonical
    Then the candidate is not canonical

  Scenario: a value with no slug-able characters is rejected
    Given the slug candidate "!!!"
    When I validate whether the candidate is canonical
    Then the candidate is not canonical
