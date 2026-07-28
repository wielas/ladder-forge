Feature: Chunk branch names
  Chunk branch names combine a lowercase chunk id with the slugified title.

  Scenario: an uppercase chunk id is normalized
    Given the chunk id "C4" and the title "Derive Branch Name"
    When I build the branch name
    Then it is "chunk/c4-derive-branch-name"

  Scenario: a lowercase chunk id remains lowercase
    Given the chunk id "c4" and the title "Derive Branch Name"
    When I build the branch name
    Then it is "chunk/c4-derive-branch-name"

  Scenario: a title that slugifies to nothing is rejected
    Given the chunk id "C4" and the title "!!!"
    When I build the branch name
    Then it raises ValueError
