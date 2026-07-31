Feature: Normalize labels
  Human labels become compact machine-facing values.

  Scenario: surrounding and repeated whitespace is normalized
    Given the label "  Ready   for Review  "
    When I normalize the label
    Then the normalized label is "ready-for-review"
