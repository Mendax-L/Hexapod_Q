import mujoco
import mujoco.viewer
import time
import numpy as np
import math

l0 = 33.0 * math.sqrt(3)
l1 = 60.0
l2 = 135.0
l3 = 199.85

# l0 = 33.0 * math.sqrt(3)
# l1 = 60.0
# l2 = 135.0
# l3 = 99.85


m = mujoco.MjModel.from_xml_path('/home/kevin/PycharmProjects/spider_robot/urdf/spider_robot_0826_lz.xml')
d = mujoco.MjData(m)

RAD = math.pi/180.0
offset = 30
theta1_ori = np.array([offset, 0, -offset, offset, 0, -offset], dtype=np.float32)*RAD

theta2_ori = -30*RAD
theta3_ori = -60*RAD

# beta = 30*RAD
# x_b_0 = forward_base(np.array([theta1, theta2, theta3]), beta)
# x_b_1 = x_b_0 + np.array([25, 0, 0], dtype=np.float32)
#
# theta_b_0 = backward_base(x_b_0, beta)/RAD
# theta_b_1 = backward_base(x_b_1, beta)/RAD
#
# print(x_b_0)
# print(theta_b_0)


def linear_interpolation(t1, t2, t, x1, x2):
    return (t-t1)/(t2-t1)*(x2-x1) + x1


with mujoco.viewer.launch_passive(m, d) as viewer:

    START = time.time()
    start = time.time()
    d.model.opt.gravity = (0, 0, -1)

    while viewer.is_running():

        current = time.time()

        if current-START > 3:
            d.model.opt.gravity = (0, 0, 0)

        TT = 2  # 半周期
        mode = 0

        step = (current - start) / TT

        # --------------------------------------------------------------------------------------------------------------
        t1 = START + 0
        t2 = START + 5
        CTRL_0 = np.array([-np.pi / 6, -np.pi / 3, -np.pi / 6, 0, 0, 0, 1,
                           0, 0, 0, 0, 0, 0, 0,
                           +np.pi / 6, -np.pi / 3, -np.pi / 6, 0, 0, 0, 0,
                           -np.pi / 6, -np.pi / 3, -np.pi / 6, 0, 0, 0, 0,
                           0, 0, 0, 0, 0, 0, 0,
                           +np.pi / 6, -np.pi / 3, -np.pi / 6, 0, 0, 0, 1,
                           ])
        if t2 > current > t1:
            d.ctrl = CTRL_0

        for i in range(3):
            # --------------------------------------------------------------------------------------------------------------
            t1 = START + 5
            t2 = START + 15
            CTRL_1 = np.array([-np.pi / 6,  np.pi / 3,  np.pi / 6, 0, 0, 0, 1,
                               0, 0, 0, 0, 0, 0, 0,
                               +np.pi / 6, np.pi / 3, np.pi / 6, 0, 0, 0, 1,
                               -np.pi / 6, np.pi / 3, np.pi / 6, 0, 0, 0, 1,
                               0, 0, 0, 0, 0, 0, 0,
                               +np.pi / 6,  np.pi / 3,  np.pi / 6, 0, 0, 0, 1,
                               ])
            if t2 > current > t1:
                d.ctrl = linear_interpolation(t1, t2, current, CTRL_0, CTRL_1)

            # --------------------------------------------------------------------------------------------------------------
            t1 = START + 15
            t2 = START + 16
            CTRL_2 = np.array([-np.pi / 6,  np.pi / 3,  np.pi / 6, 0, 0, 0, 0,
                               0, 0, 0, 0, 0, 0, 0,
                               +np.pi / 6, np.pi / 3, np.pi / 6, 0, 0, 0, 1,
                               -np.pi / 6, np.pi / 3, np.pi / 6, 0, 0, 0, 1,
                               0, 0, 0, 0, 0, 0, 0,
                               +np.pi / 6,  np.pi / 3,  np.pi / 6, 0, 0, 0, 0,
                               ])
            if t2 > current > t1:
                d.ctrl = linear_interpolation(t1, t2, current, CTRL_1, CTRL_2)

            # --------------------------------------------------------------------------------------------------------------
            t1 = START + 16
            t2 = START + 26
            CTRL_3 = np.array([-np.pi / 6, -np.pi / 3, -np.pi / 6, 0, 0, 0, 1,
                               0, 0, 0, 0, 0, 0, 0,
                               +np.pi / 6, -np.pi / 3, -np.pi / 6, 0, 0, 0, 1,
                               -np.pi / 6, -np.pi / 3, -np.pi / 6, 0, 0, 0, 1,
                               0, 0, 0, 0, 0, 0, 0,
                               +np.pi / 6, -np.pi / 3, -np.pi / 6, 0, 0, 0, 1,
                               ])
            if t2 > current > t1:
                d.ctrl = linear_interpolation(t1, t2, current, CTRL_2, CTRL_3)

            # --------------------------------------------------------------------------------------------------------------
            t1 = START + 26
            t2 = START + 27
            CTRL_4 = np.array([-np.pi / 6, -np.pi / 3, -np.pi / 6, 0, 0, 0, 1,
                               0, 0, 0, 0, 0, 0, 0,
                               +np.pi / 6, -np.pi / 3, -np.pi / 6, 0, 0, 0, 0,
                               -np.pi / 6, -np.pi / 3, -np.pi / 6, 0, 0, 0, 0,
                               0, 0, 0, 0, 0, 0, 0,
                               +np.pi / 6, -np.pi / 3, -np.pi / 6, 0, 0, 0, 1,
                               ])
            if t2 > current > t1:
                d.ctrl = linear_interpolation(t1, t2, current, CTRL_3, CTRL_4)
            # --------------------------------------------------------------------------------------------------------------

            if current > t2:
                START = current - 5
                start = current - 5

            mujoco.mj_step(m, d)

            with viewer.lock():
                viewer.opt.flags[mujoco.mjtVisFlag.mjVIS_CONTACTPOINT] = int(d.time % 2)

            # Pick up changes to the physics state, apply perturbations, update options from GUI.
            viewer.sync()

            # Rudimentary time keeping, will drift relative to wall clock.
            time_until_next_step = m.opt.timestep - (time.time() - current)
            if time_until_next_step > 0:
                time.sleep(time_until_next_step)
