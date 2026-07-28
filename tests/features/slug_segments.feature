Feature: Slug segments
  Splitting canonical slugs into immutable segments, so callers can work with
  normalized title components without duplicating slug rules.

  Scenario: a plain title becomes canonical slug segments
    Given the value "Forge Recovery Probe"
    When I split it into slug segments
    Then the segments are (forge, recovery, probe)

  Scenario: a value that slugifies to nothing is rejected
    Given the value "!!!"
    When I split it into slug segments
    Then it raises ValueError
