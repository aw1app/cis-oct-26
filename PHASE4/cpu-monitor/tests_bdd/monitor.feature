Feature: CPU utilization monitoring
  Scenario: High CPU utilization
    Given CPU utilization of 85
    When CPU is evaluated
    Then a high CPU alert is generated