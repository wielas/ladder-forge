Feature: Qualified keys
  Namespaces and labels can be composed into reusable qualified keys.

  Scenario: a namespace and label become a qualified key
    Given namespace "Team Alpha" and label "Forge Probe"
    When I derive a qualified key
    Then it is "team-alpha/forge-probe"

  Scenario: an invalid namespace is rejected
    Given namespace "!!!" and label "Forge Probe"
    When I derive a qualified key
    Then it raises ValueError
