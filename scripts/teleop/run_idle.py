# Copyright (c) 2025, The Berkeley Humanoid Lite Project Developers.

import numpy as np
from loop_rate_limiters import RateLimiter

from berkeley_humanoid_lite_lowlevel.robot.bimanual import Bimanual


np.set_printoptions(precision=3, suppress=True)

rate = RateLimiter(100)

robot = Bimanual()

robot.start(kp=20, kd=2, torque_limit=0.5)

try:
    while True:
        # 10 arm joints and 2 grippers
        obs = robot.step(np.zeros((12,), dtype=np.float32))

        print(obs)

        rate.sleep()

except KeyboardInterrupt:
    print("Stopping robot due to keyboard interrupt.")

robot.stop()
