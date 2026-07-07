Feature: Trading Account Creation

  As an operations user

  I want to create a trading account

  So that new customers can begin trading

  Scenario: Create a valid cash trading account

    Given a customer has completed onboarding

    When the operations user creates a Cash account

    Then the account is successfully created

    And the account status is Active

    And the initial balance is 0