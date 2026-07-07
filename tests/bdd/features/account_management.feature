Feature: Trading Account Management

  As an operator user
  I want to view trading accounts
  so that I can support customer operations

  Scenario: Retrieve active trading accounts

    Given the trading system contains active customer accounts

    When an operations user requrest the account list

    Then the system returns all active trading accounts

    And every account contains an account ID

    And every account contains a settlement currency
