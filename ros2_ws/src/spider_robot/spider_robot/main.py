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

def rotate_z(theta):
    R = np.eye(3, 3, dtype=np.float32)
    R[0, 0] = math.cos(theta)
    R[1, 1] = math.cos(theta)
    R[0, 1] = -math.sin(theta)
    R[1, 0] = math.sin(theta)
    return R


def Td_xyz(a, b, c):
    T = np.eye(4, 4, dtype=np.float32)
    T[0, 3] = a  # 这里要确认正负
    T[1, 3] = b  # 这里要确认正负
    T[2, 3] = c  # 这里要确认正负
    return T


def Tr_x(theta):
    T = np.eye(4, 4, dtype=np.float32)
    T[1, 1] = math.cos(theta)
    T[2, 2] = math.cos(theta)
    T[1, 2] = -math.sin(theta)
    T[2, 1] = math.sin(theta)
    return T


def Tr_y(theta):
    T = np.eye(4, 4, dtype=np.float32)
    T[0, 0] = math.cos(theta)
    T[2, 2] = math.cos(theta)
    T[0, 2] = math.sin(theta)
    T[2, 0] = -math.sin(theta)
    return T


def Tr_z(theta):
    T = np.eye(4, 4, dtype=np.float32)
    T[0, 0] = math.cos(theta)
    T[1, 1] = math.cos(theta)
    T[0, 1] = -math.sin(theta)
    T[1, 0] = math.sin(theta)
    return T


def forward_base(theta, beta):
    global l0
    global l1
    global l2
    global l3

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

    # xb = x[0:3]

    return x


def forward_world(theta, beta):  #, base_tran_abc, base_angle_321):

    global l0
    global l1
    global l2
    global l3

    a = 0
    b = 0
    c = -l2*math.sin(theta[1]) - l3*math.sin(theta[1] + theta[2]) # 需要计算

    alpha_w = 0
    beta_w = 0
    gama_w = 0

    pw = Td_xyz(a, b, c) @ Tr_z(gama_w) @ Tr_y(beta_w) @ Tr_x(alpha_w) @ forward_base(theta, beta)
    return pw


def backward_world(pw, beta, base_tran_abc, base_angle_321):
    a = base_tran_abc[0]
    b = base_tran_abc[1]
    c = base_tran_abc[2]
    alpha_w = base_angle_321[2]
    beta_w = base_angle_321[1]
    gama_w = base_angle_321[0]

    T_w_b = Td_xyz(a, b, c) @ Tr_z(gama_w) @ Tr_y(beta_w) @ Tr_x(alpha_w)
    pb = np.linalg.inv(T_w_b) @ pw

    return backward_base(pb, beta)


def backward_base(x, beta):

    global l0
    global l1
    global l2
    global l3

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


m = mujoco.MjModel.from_xml_path('/home/kevin/ros2_ws/src/spider_robot/spider_robot/urdf/spider_robot_0826_lz.xml')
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


with mujoco.viewer.launch_passive(m, d) as viewer:

    START = time.time()
    start = time.time()
    d.model.opt.gravity = (0, 0, -1)
    condition = np.array([0, 1, 0, 1, 0, 1], dtype=np.float32)

    while viewer.is_running():

        current = time.time()

        if current-START > 3:
            d.model.opt.gravity = (0, 0, 1)

        TT = 2  # 半周期
        mode = 0

        if current > start + TT:
            print(start, current)
            start = start + TT
            condition = np.array([1, 1, 1, 1, 1, 1], dtype=np.float32) - condition

        step = (current - start) / TT

        d.ctrl = np.array([0, -np.pi / 3, -np.pi / 6, 0, 0, 0, 1,
                           0, -np.pi / 3, -np.pi / 6, 0, 0, 0, 1,
                           0, -np.pi / 3, -np.pi / 6, 0, 0, 0, 1,
                           0, -np.pi / 3, -np.pi / 6, 0, 0, 0, 1,
                           0, -np.pi / 3, -np.pi / 6, 0, 0, 0, 1,
                           0, -np.pi / 3, -np.pi / 6, 0, 0, 0, 1,
                           ])

        # theta2_ori = theta2_ori + 0.000
        # theta3_ori = -90 * RAD - theta2_ori

        for i in [0, 1, 2, 3, 4, 5]:

            beta = (30.0 + i * 60.0) * RAD
            x_b_0 = forward_base(np.array([theta1_ori[i], theta2_ori, theta3_ori]), beta)
            x_b = x_b_0

            x_w_0 = forward_world(np.array([theta1_ori[i], theta2_ori, theta3_ori]), beta)

            # 平移
            if mode == 0:

                dx = 20.0
                dy = 0.0

                # 摆动相
                if condition[i] > 0.5:
                    x_b = x_b_0[0:3] + np.array([-dx*math.cos(math.pi * step), -dy*math.cos(math.pi * step), 100*math.sin(math.pi*step)], dtype=np.float32)
                    # x_b = x_b_0[0:3] + np.array([-dx-dx*math.cos(math.pi * step), -dy*math.cos(math.pi * step), 100*math.sin(math.pi*step)], dtype=np.float32)
                    theta = backward_base(x_b, beta)
                    adhere = 0

                # 支撑相
                else:
                    x_b = x_b_0[0:3] + np.array([+dx*math.cos(math.pi * step), +dy*math.cos(math.pi * step), 0.0], dtype=np.float32)
                    # x_b = x_b_0[0:3] + np.array([-dx+dx*math.cos(math.pi * step), +dy*math.cos(math.pi * step), 0.0], dtype=np.float32)
                    theta = backward_base(x_b, beta)
                    adhere = 1

            # 旋转
            elif mode == 1:
                # 摆动相
                d_theta = -30.0*math.pi/180.0

                if condition[i] > 0.5:
                    x_b = rotate_z(-0.5*d_theta + d_theta*step)@x_b_0[0:3] + np.array([0.0, 0.0, 50*math.sin(math.pi*step)], dtype=np.float32)
                    theta = backward_base(x_b, beta)
                    adhere = 0

                # 支撑相
                else:
                    x_b = rotate_z(0.5*d_theta - d_theta*step)@x_b_0[0:3]
                    theta = backward_base(x_b, beta)
                    adhere = 1

            elif mode == 2:  # 原地旋转Z轴
                c = - l2 * math.sin(theta1_ori[1]) - l3 * math.sin(theta2_ori + theta3_ori)  # 需要计算
                theta = backward_world(x_w_0, beta,
                                       np.array([0, 0, c], dtype=np.float32),  # a, b, c
                                       np.array([0.3*math.sin(step*2*math.pi), 0, 0], dtype=np.float32))  # base_angle_321
                adhere = 1

            elif mode == 3:  # 原地旋转Y轴
                c = - l2 * math.sin(theta1_ori[1]) - l3 * math.sin(theta2_ori + theta3_ori)  # 需要计算
                theta = backward_world(x_w_0, beta,
                                       np.array([0, 0, c], dtype=np.float32),  # a, b, c
                                       np.array([0, 0.15*math.sin(step*2*math.pi), 0], dtype=np.float32))  # base_angle_321
                adhere = 1

            elif mode == 4:  # 原地旋转X轴
                c = - l2 * math.sin(theta1_ori[1]) - l3 * math.sin(theta2_ori + theta3_ori)  # 需要计算
                theta = backward_world(x_w_0, beta,
                                       np.array([0, 0, c], dtype=np.float32),  # a, b, c
                                       np.array([0, 0, 0.15*math.sin(step*2*math.pi)], dtype=np.float32))  # base_angle_321
                adhere = 1

            elif mode == 5:  # 原地平移XY
                c = - l2 * math.sin(theta1_ori[1]) - l3 * math.sin(theta2_ori + theta3_ori)  # 需要计算
                theta = backward_world(x_w_0, beta,
                                       np.array([30*math.cos(step*2*math.pi), 30*math.sin(step*2*math.pi), c], dtype=np.float32),  # a, b, c
                                       np.array([0, 0, 0], dtype=np.float32))  # base_angle_321
                adhere = 1

            elif mode == 6:  # 原地平移Z
                c = - l2 * math.sin(theta1_ori[1]) - l3 * math.sin(theta2_ori + theta3_ori)  # 需要计算
                theta = backward_world(x_w_0, beta,
                                       np.array([0, 0, 20*math.sin(step*2*math.pi)+c], dtype=np.float32),  # a, b, c
                                       np.array([0, 0, 0], dtype=np.float32))  # base_angle_321
                adhere = 1

            # theta[2] = -90.0*math.pi/180.0 - theta[1]
            d.ctrl[i * 7 + 0] = theta[0]
            d.ctrl[i * 7 + 1] = theta[1]
            d.ctrl[i * 7 + 2] = theta[2]
            d.ctrl[i * 7 + 6] = adhere

        mujoco.mj_step(m, d)

        with viewer.lock():
            viewer.opt.flags[mujoco.mjtVisFlag.mjVIS_CONTACTPOINT] = int(d.time % 2)

        # Pick up changes to the physics state, apply perturbations, update options from GUI.
        viewer.sync()

        # Rudimentary time keeping, will drift relative to wall clock.
        time_until_next_step = m.opt.timestep - (time.time() - current)
        if time_until_next_step > 0:
            time.sleep(time_until_next_step)


