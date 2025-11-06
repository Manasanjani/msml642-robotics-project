class PIDController:
    def __init__(self, kp=1.0, ki=0.0, kd=0.0):
        self.kp = kp
        self.ki = ki
        self.kd = kd

    def control(self, error):
        return self.kp * error

if __name__ == "__main__":
    pid = PIDController()
    output = pid.control(0.5)
    print("PID output:", output)
