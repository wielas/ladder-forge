Feature: Slugify
  Turning human titles into URL-safe slugs, so chunk branches and card ids can
  be derived from a title without hand-editing.

  Scenario: a plain title becomes a lowercase hyphenated slug
    Given the title "Hello Forge World"
    When I slugify it
    Then the slug is "hello-forge-world"

  Scenario: punctuation and repeated separators collapse
    Given the title "Rung 1 -- real repo, no agents!"
    When I slugify it
    Then the slug is "rung-1-real-repo-no-agents"

  Scenario: a title that slugifies to nothing is rejected
    Given the title "!!!"
    When I slugify it
    Then it raises ValueError
