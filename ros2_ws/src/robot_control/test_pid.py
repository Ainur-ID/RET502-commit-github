from pid import PID

def test_proporsional_saja():
    pid = PID(kp=2.0)
    assert pid.update(setpoint=10, measurement=8, dt=0.1) == 4.0

def test_error_nol_keluaran_nol():
    pid = PID(kp=1.0, ki=0.5, kd=0.1)
    assert pid.update(5, 5, 0.1) == 0.0

def test_integral_menumpuk():
    pid = PID(kp=0.0, ki=1.0)
    pid.update(1, 0, 1.0)
    assert pid.update(1, 0, 1.0) == 2.0
