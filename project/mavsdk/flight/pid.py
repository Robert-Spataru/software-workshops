import pygame, numpy as np, math, time

WIDTH, HEIGHT = 800, 800
FPS = 60
DT = 1.0 / FPS
CAR_COLOR = (70, 200, 255)
WP_COLOR = (255, 80, 100)
BG_COLOR = (20, 22, 28)

class PID:
    def __init__(self, kp, ki, kd, target):
        """
        Initialize a variable-dimension PID controller.

        Args:
            kp (float or list): Proportional gain(s) per axis (or scalar).
            ki (float or list): Integral gain(s) per axis (or scalar).
            kd (float or list): Derivative gain(s) per axis (or scalar).
            target (tuple or array): Target position of any dimension.
        """
        self.kp = kp
        self.ki = ki
        self.kd = kd
        self.target = target
        self.integral = np.zeros_like(self.target)
        self.prev_error = np.zeros_like(self.target)
        self.current_pos = np.zeros_like(self.target)


    def reset(self, target=None):
        """
        Reset the internal state of the PID controller.

        Args:
            target (optional): New target to reset to.
        """
        self.target = target
        self.integral = np.zeros_like(self.target)
        self.prev_error = np.zeros_like(self.target)

    def get_error(self):
        """
        Returns:
            float: Magnitude of the last error vector.
        """
        return self.target - self.current_pos


    def update(self, current_pos, dt):
        """
        Compute the PID control signal.

        Args:
            current_pos (array-like): Current position (any dimension).
            dt (float): Time delta in seconds.

        Returns:
            np.ndarray: Control output vector.
        """
        self.current_pos = current_pos
        error = self.get_error()
        self.integral += error * dt
        derivative = (error - self.prev_error) / dt
        self.prev_error = error
        amt = self.kp * error + self.ki * self.integral + self.kd * derivative
        return amt


class SimplePygameEnv:
    def __init__(self):
        self.pos = np.random.uniform(40, WIDTH - 40, size=2)
        self.wp = np.random.uniform(40, WIDTH - 40, size=2)
        self.dt = DT

    def reset_waypoint(self):
        self.wp = np.random.uniform(40, WIDTH - 40, size=2)

    def step(self, vel):
        self.pos += vel * self.dt
        self.pos = np.clip(self.pos, 0, WIDTH)
        if np.linalg.norm(self.wp - self.pos) < 10:  # threshold adjusted for larger space
            self.reset_waypoint()


def run_simple_pid(seconds=20):
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Simple PID Controller Demo")
    clock = pygame.time.Clock()

    env = SimplePygameEnv()
    pid = PID(1, 0, 0.1, env.wp)

    end_time = time.time() + seconds
    running = True
    while running and time.time() < end_time:
        for e in pygame.event.get():
            if e.type == pygame.QUIT:
                running = False