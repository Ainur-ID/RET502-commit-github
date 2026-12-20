class PID:
    def __init__(self, kp, ki=0.0, kd=0.0, out_min=-100.0, out_max=100.0):
        self.kp, self.ki, self.kd = kp, ki, kd
        self.out_min, self.out_max = out_min, out_max
        self.integral = 0.0
        self.prev_error = 0.0

    def update(self, setpoint, measurement, dt):
        error = setpoint - measurement
        derivative = (error - self.prev_error) / dt if dt > 0 else 0.0
        self.prev_error = error

        # hitung keluaran sementara dengan integral kandidat
        candidate = self.integral + error * dt
        out = self.kp * error + self.ki * candidate + self.kd * derivative

        # anti-windup: integral hanya diperbarui jika keluaran tidak jenuh
        if self.out_min < out < self.out_max:
            self.integral = candidate
        return max(self.out_min, min(self.out_max, out))
