from pytest_bdd import scenario, given, when, then
from cpu import is_high_cpu

@scenario("monitor.feature", "High CPU utilization")
def test_alert():
    pass

@given("CPU utilization of 85", target_fixture="cpu")
def cpu_value():
    return 85

@when("CPU is evaluated", target_fixture="result")
def evaluate(cpu):
    return is_high_cpu(cpu)

@then("a high CPU alert is generated")
def check(result):
    assert result is True