Feature: Unique slugs
  Slugs can be disambiguated from ones that are already in use by adding the
  first available numeric suffix.

  Scenario: the base slug is used when it is available
    Given no existing slugs
    When I make a unique slug for "Hello World"
    Then it is "hello-world"

  Scenario: a collision uses the second slug
    Given existing slugs "hello-world"
    When I make a unique slug for "Hello World"
    Then it is "hello-world-2"

  Scenario: occupied suffixes are skipped
    Given existing slugs "hello-world" and "hello-world-2"
    When I make a unique slug for "Hello World"
    Then it is "hello-world-3"

  Scenario: a title that slugifies to nothing is rejected
    Given no existing slugs
    When I make a unique slug for "!!!"
    Then it raises ValueError
