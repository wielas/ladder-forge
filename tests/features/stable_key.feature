Feature: Stable keys
  Human labels can be converted to reusable URL-safe keys.

  Scenario: a human label becomes a stable key
    Given the label "Forge Dependency Probe"
    When I derive its stable key
    Then it is "forge-dependency-probe"

  Scenario: a label that slugifies to nothing is rejected
    Given the label "!!!"
    When I derive its stable key
    Then it raises ValueError
