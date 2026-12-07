
import pytest

from cpu import is_high_cpu
from cpu import CPU_ALERT_THRESHOLD
from conftest import threshold_cpu_value

@pytest.mark.parametrize("cpu, expected", 
[(50, False), (79, False),(threshold_cpu_value, True), (81, True), (95, True), (100, True)])
def test_cpu_alert(cpu, expected):
    assert is_high_cpu(cpu) is expected

# Negative Test cases
def test_negative__high_cpu():
    with pytest.raises(ValueError):
        is_high_cpu(-1)