Feature: Truncate text for display
  Titles can be shortened to a display limit without cutting a word in half
  when a complete word can fit.

  Scenario Outline: text at or under the limit is unchanged
    Given the text "<text>"
    And the display limit is <limit>
    When I truncate the text
    Then the truncated text is "<expected>"

    Examples:
      | text        | limit | expected    |
      | Short title | 11    | Short title |
      | Brief       | 10    | Brief       |

  Scenario: longer text is cut at the last whitespace that fits
    Given the text "Hello brave world"
    And the display limit is 12
    When I truncate the text
    Then the truncated text is "Hello brave…"

  Scenario: the first word is hard-truncated when it does not fit
    Given the text "Supercalifragilistic words"
    And the display limit is 8
    When I truncate the text
    Then the truncated text is "Superca…"

  Scenario: a limit below one is rejected
    Given the text "A title"
    And the display limit is 0
    When I truncate the text
    Then truncating raises ValueError
