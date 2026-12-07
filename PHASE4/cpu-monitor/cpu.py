
CPU_ALERT_THRESHOLD = 80

def is_high_cpu(cpu):
    if not 0 <= cpu <= 100:
        raise ValueError('Invalid CPU')
    return cpu >= CPU_ALERT_THRESHOLD