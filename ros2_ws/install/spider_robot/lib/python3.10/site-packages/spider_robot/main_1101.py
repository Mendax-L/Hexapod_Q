import mujoco
import mujoco.viewer
import time
import numpy as np
import math


def rotate_z(theta):
    R = np.eye(3, 3, dtype=np.float32)
    R[0, 0] = math.cos(theta)
    R[1, 1] = math.cos(theta)
    R[0, 1] = -math.sin(theta)
    R[1, 0] = math.sin(theta)
    return R


def forward_base(theta, beta):
    l0 = 33.0 * math.sqrt(3)
    l1 = 60.0
    l2 = 135.0
    l3 = 99.85
    x0 = np.array([0, 0, 0, 0], dtype=np.float32)
    x0[0] = math.cos(theta[0]) * (l1 + l2 * math.cos(theta[1]) + l3 * math.cos(theta[1] + theta[2]))
    x0[1] = math.sin(theta[0]) * (l1 + l2 * math.cos(theta[1]) + l3 * math.cos(theta[1] + theta[2]))
    x0[2] = l2 * math.sin(theta[1]) + l3 * math.sin(theta[1] + theta[2])
    x0[3] = 1

    T_b_0 = np.eye(4, 4, dtype=np.float32)
    T_b_0[0, 0] = math.cos(beta)
    T_b_0[0, 1] = -math.sin(beta)
    T_b_0[0, 3] = l0 * math.cos(beta)
    T_b_0[1, 0] = math.sin(beta)
    T_b_0[1, 1] = math.cos(beta)
    T_b_0[1, 3] = l0 * math.sin(beta)

    x = T_b_0 @ x0
    xb = x[0:3]
    return xb


def backward_base(x, beta):
    l0 = 33.0 * math.sqrt(3)
    l1 = 60.0
    l2 = 135.0
    l3 = 99.85

    theta = np.array([0, 0, 0], dtype=np.float32)
    xb = x[0]
    yb = x[1]
    zb = x[2]

    x0 = xb * math.cos(beta) + yb * math.sin(beta) - l0
    y0 = -xb * math.sin(beta) + yb * math.cos(beta)
    z0 = zb

    a = math.sqrt(x0**2 + y0**2) - l1
    b = z0
    theta[0] = math.atan2(y0, x0)
    cos_theta3 = (a**2 + b**2 - l2**2 - l3**2) / (2 * l2 * l3)
    if cos_theta3 > 1:
        cos_theta3 = 1
    elif cos_theta3 < -1:
        cos_theta3 = -1
    theta[2] = -math.acos(cos_theta3)
    k1 = l2 + l3 * math.cos(theta[2])
    k2 = l3 * math.sin(theta[2])
    theta[1] = math.atan2(b, a) - math.atan2(k2, k1)

    return theta


m = mujoco.MjModel.from_xml_path('/home/kevin/PycharmProjects/spider_robot/urdf/spider_robot_0826.xml')
d = mujoco.MjData(m)

RAD = math.pi/180.0
offset = 0
theta1_ori = np.array([offset, 0, -offset, offset, 0, -offset], dtype=np.float32)*RAD
theta2_ori = -20*RAD
theta3_ori = -70*RAD

# beta = 30*RAD
# x_b_0 = forward_base(np.array([theta1, theta2, theta3]), beta)
# x_b_1 = x_b_0 + np.array([25, 0, 0], dtype=np.float32)
#
# theta_b_0 = backward_base(x_b_0, beta)/RAD
# theta_b_1 = backward_base(x_b_1, beta)/RAD
#
# print(x_b_0)
# print(theta_b_0)


with mujoco.viewer.launch_passive(m, d) as viewer:

    start = time.time()
    condition = np.array([0, 1, 0, 1, 0, 1], dtype=np.float32)

    while viewer.is_running():

        current = time.time()

        TT = 3.0  # 半周期
        mode = 0

        if current > start + TT:
            print(start, current)
            start = start + TT
            condition = np.array([1, 1, 1, 1, 1, 1], dtype=np.float32) - condition

        step = (current - start) / TT

        d.ctrl = np.array([0, np.pi / 3, np.pi / 6, 0, 0, 0,
                           0, np.pi / 3, np.pi / 6, 0, 0, 0,
                           0, np.pi / 3, np.pi / 6, 0, 0, 0,
                           0, np.pi / 3, np.pi / 6, 0, 0, 0,
                           0, np.pi / 3, np.pi / 6, 0, 0, 0,
                           0, np.pi / 3, np.pi / 6, 0, 0, 0,
                           ])

        # theta2_ori = theta2_ori + 0.000
        # theta3_ori = -90 * RAD - theta2_ori

        for i in [0, 1, 2, 3, 4, 5]:

            beta = (30.0 + i * 60.0) * RAD
            x_b_0 = forward_base(np.array([theta1_ori[i], theta2_ori, theta3_ori]), beta)
            x_b = x_b_0

            # 平移
            if mode == 0:

                dx = 40.0
                dy = 0.0

                # 摆动相
                if condition[i] > 0.5:
                    x_b = x_b_0 + np.array([-dx*math.cos(math.pi * step), -dy*math.cos(math.pi * step), 50*math.sin(math.pi*step)], dtype=np.float32)
                    theta = backward_base(x_b, beta)

                # 支撑相
                else:
                    x_b = x_b_0 + np.array([+dx*math.cos(math.pi * step), +dy*math.cos(math.pi * step), 0.0], dtype=np.float32)
                    theta = backward_base(x_b, beta)

            # 旋转
            else:
                # 摆动相
                d_theta = -45.0*math.pi/180.0

                if condition[i] > 0.5:
                    x_b = rotate_z(-0.5*d_theta + d_theta*step)@x_b_0 + np.array([0.0, 0.0, 50*math.sin(math.pi*step)], dtype=np.float32)
                    theta = backward_base(x_b, beta)

                # 支撑相
                else:
                    x_b = rotate_z(0.5*d_theta - d_theta*step)@x_b_0
                    theta = backward_base(x_b, beta)

            # theta[2] = -90.0*math.pi/180.0 - theta[1]
            d.ctrl[i * 6 + 0] = theta[0]
            d.ctrl[i * 6 + 1] = theta[1]
            d.ctrl[i * 6 + 2] = theta[2]

        mujoco.mj_step(m, d)

        with viewer.lock():
            viewer.opt.flags[mujoco.mjtVisFlag.mjVIS_CONTACTPOINT] = int(d.time % 2)

        # Pick up changes to the physics state, apply perturbations, update options from GUI.
        viewer.sync()

        # Rudimentary time keeping, will drift relative to wall clock.
        time_until_next_step = m.opt.timestep - (time.time() - current)
        if time_until_next_step > 0:
            time.sleep(time_until_next_step)


