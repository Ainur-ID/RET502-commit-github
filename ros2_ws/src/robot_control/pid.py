class PID:
    def __init__(self, kp, ki=0.0, kd=0.0):
        self.kp, self.ki, self.kd = kp, ki, kd

    def update(self, setpoint, measurement, dt):
        error = setpoint - measurement
        return self.kp * error
