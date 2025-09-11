import time
import numpy as np
import math
import mujoco
import mujoco.viewer

from PyQt5.QtCore import pyqtSignal, QObject, Qt
from time import sleep

from PyQt5.QtCore import QThread, pyqtSignal


class spider_rod_climb(QThread):

    progress_signal = pyqtSignal(str)

    def run(self):
        
        for i in range(10):
            self.progress_signal.emit("front_open")
            sleep(1)
            self.progress_signal.emit("release")
            sleep(0.5)
            self.progress_signal.emit("long")
            sleep(3)
            self.progress_signal.emit("front_close")
            sleep(3)
            self.progress_signal.emit("release")
            sleep(1)
            self.progress_signal.emit("back_open")
            sleep(1)
            self.progress_signal.emit("release")
            sleep(0.5)
            self.progress_signal.emit("short")
            sleep(3)
            self.progress_signal.emit("back_close")
            sleep(3)
            self.progress_signal.emit("release")
            sleep(1)


class spider_worker(QThread):
    # 自定义信号，用于与主线程通信
    # progress_signal = pyqtSignal(int)
    # finished_signal = pyqtSignal(str)

    ctrl_signal = pyqtSignal(list)

    l0 = 33.0 * math.sqrt(3)
    l1 = 60.0
    l2 = 135.0
    l3 = 199.85 # 99.85, 119.85

    offset = 0

    d_theta = -0.0*math.pi/180.0 ## -30, 30
    dx = 0.0
    dy = 0.0
    
    mode = 1
    
    def set_mode(self, value):
        self.mode = value
    
    def set_offset(self, value):
        self.offset = value

    def set_d_theta(self, value):
        self.d_theta = value*math.pi/180.0
    
    def set_d_x(self, value):
        self.dx = value

    def set_d_y(self, value):
        self.dy = value

    def run(self):
        
        # self.mode = 2  # 0: forward, 1: rotate, 2: locally
        half_episode = 0

        l0 = self.l0
        l1 = self.l1
        l2 = self.l2
        l3 = self.l3

        RAD = math.pi/180.0

        # self.offset = 0
        # if self.mode == 0:
        #     self.offset = 30 # 30

        theta1_ori = np.array([self.offset, 0, -self.offset, self.offset, 0, -self.offset], dtype=np.float32)*RAD
        theta2_ori = -30*RAD
        theta3_ori = -60*RAD

        START = time.time()
        start = time.time()

        condition = np.array([0, 1, 0, 1, 0, 1], dtype=np.float32)

        # m = mujoco.MjModel.from_xml_path('/home/kevin/PycharmProjects/spider_robot/urdf/spider_robot_0826_lz.xml')
        m = mujoco.MjModel.from_xml_path('/home/kevin/ros2_ws/src/spider_robot/spider_robot/urdf/spider_robot_0826_lz.xml')
        d = mujoco.MjData(m)

        viewer =  mujoco.viewer.launch_passive(m, d)

        if True:

            ctrl = np.array([0, theta2_ori, theta3_ori, 0, 0, 0, 1,
                             0, theta2_ori, theta3_ori, 0, 0, 0, 1,
                             0, theta2_ori, theta3_ori, 0, 0, 0, 1,
                             0, theta2_ori, theta3_ori, 0, 0, 0, 1,
                             0, theta2_ori, theta3_ori, 0, 0, 0, 1,
                             0, theta2_ori, theta3_ori, 0, 0, 0, 1,])
            
            ctrl_24 = [ctrl[0]/RAD, ctrl[1]/RAD, ctrl[2]/RAD, 0/RAD, 
                       ctrl[0+7]/RAD, ctrl[1+7]/RAD, ctrl[2+7]/RAD, 0/RAD, 
                       ctrl[0+14]/RAD, ctrl[1+14]/RAD, ctrl[2+14]/RAD, 0/RAD, 
                       ctrl[0+21]/RAD, ctrl[1+21]/RAD, ctrl[2+21]/RAD, 0/RAD, 
                       ctrl[0+28]/RAD, ctrl[1+28]/RAD, ctrl[2+28]/RAD, 0/RAD, 
                       ctrl[0+35]/RAD, ctrl[1+35]/RAD, ctrl[2+35]/RAD, 0/RAD ]
            
            self.ctrl_signal.emit(ctrl_24)

            sleep(3)

        
        while viewer.is_running():

            print(time.time())

            current = time.time()

            TT = 2  # 半周期

            theta1_ori = np.array([self.offset, 0, -self.offset, self.offset, 0, -self.offset], dtype=np.float32)*RAD
            theta2_ori = -30*RAD
            theta3_ori = -60*RAD

            if current > start + TT:
                print(start, current)
                start = start + TT
                condition = np.array([1, 1, 1, 1, 1, 1], dtype=np.float32) - condition
                
                if self.mode >= 2:
                    half_episode = half_episode + 1
                    if half_episode >= 1:
                        half_episode = 0
                            
                        self.mode = self.mode + 1
                        if self.mode == 10:
                            break

                elif self.mode == 0:
                    pass

            step = (current - start) / TT

            ctrl = np.array([0, theta2_ori, theta3_ori, 0, 0, 0, 1,
                             0, theta2_ori, theta3_ori, 0, 0, 0, 1,
                             0, theta2_ori, theta3_ori, 0, 0, 0, 1,
                             0, theta2_ori, theta3_ori, 0, 0, 0, 1,
                             0, theta2_ori, theta3_ori, 0, 0, 0, 1,
                             0, theta2_ori, theta3_ori, 0, 0, 0, 1,])
            
            d.ctrl = np.array([0, theta2_ori, theta3_ori, 0, 0, 0, 1,
                               0, theta2_ori, theta3_ori, 0, 0, 0, 1,
                               0, theta2_ori, theta3_ori, 0, 0, 0, 1,
                               0, theta2_ori, theta3_ori, 0, 0, 0, 1,
                               0, theta2_ori, theta3_ori, 0, 0, 0, 1,
                               0, theta2_ori, theta3_ori, 0, 0, 0, 1,])
            
            for i in [0, 1, 2, 3, 4, 5]:

                beta = (30.0 + i * 60.0) * RAD
                x_b_0 = self.forward_base(np.array([theta1_ori[i], theta2_ori, theta3_ori]), beta)
                x_b = x_b_0
                x_w_0 = self.forward_world(np.array([theta1_ori[i], theta2_ori, theta3_ori]), beta)

                # 平移
                if self.mode == 0:
                    
                    dx = self.dx
                    dy = self.dy

                    # 摆动相
                    if condition[i] > 0.5:
                        x_b = x_b_0[0:3] + np.array([-dx*math.cos(math.pi * step), -dy*math.cos(math.pi * step), 100*math.sin(math.pi*step)], dtype=np.float32)
                        # x_b = x_b_0[0:3] + np.array([-dx-dx*math.cos(math.pi * step), -dy*math.cos(math.pi * step), 100*math.sin(math.pi*step)], dtype=np.float32)
                        theta = self.backward_base(x_b, beta)
                        adhere = 0

                        # 支撑相
                    else:
                        x_b = x_b_0[0:3] + np.array([+dx*math.cos(math.pi * step), +dy*math.cos(math.pi * step), 0.0], dtype=np.float32)
                        # x_b = x_b_0[0:3] + np.array([-dx+dx*math.cos(math.pi * step), +dy*math.cos(math.pi * step), 0.0], dtype=np.float32)
                        theta = self.backward_base(x_b, beta)
                        adhere = 1

                # 旋转
                elif self.mode == 1:
                    
                    d_theta = self.d_theta
                    # 摆动相
                    if condition[i] > 0.5:
                        x_b = self.rotate_z(-0.5*d_theta + d_theta*step)@x_b_0[0:3] + np.array([0.0, 0.0, 50*math.sin(math.pi*step)], dtype=np.float32)
                        theta = self.backward_base(x_b, beta)
                        adhere = 0

                    # 支撑相
                    else:
                        x_b = self.rotate_z(0.5*d_theta - d_theta*step)@x_b_0[0:3]
                        theta = self.backward_base(x_b, beta)
                        adhere = 1

                elif self.mode == 2:  # 原地旋转Z轴
                    # c = - l2 * math.sin(theta1_ori[1]) - l3 * math.sin(theta2_ori + theta3_ori)  # 需要计算
                    c = - l2 * math.sin(theta2_ori) - l3 * math.sin(theta2_ori + theta3_ori)  # 需要计算
                    theta = self.backward_world(x_w_0, beta,
                                                np.array([0, 0, c], dtype=np.float32),  # a, b, c
                                                np.array([0.3*math.sin(step*2*math.pi), 0, 0], dtype=np.float32))  # base_angle_321
                    adhere = 1

                elif self.mode == 3:  # 原地旋转Y轴
                    c = - l2 * math.sin(theta2_ori) - l3 * math.sin(theta2_ori + theta3_ori)  # 需要计算
                    theta = self.backward_world(x_w_0, beta,
                                                np.array([0, 0, c], dtype=np.float32),  # a, b, c
                                                np.array([0, 0.15*math.sin(step*2*math.pi), 0], dtype=np.float32))  # base_angle_321
                    adhere = 1

                elif self.mode == 4:  # 原地旋转X轴
                    c = - l2 * math.sin(theta2_ori) - l3 * math.sin(theta2_ori + theta3_ori)  # 需要计算
                    theta = self.backward_world(x_w_0, beta,
                                                np.array([0, 0, c], dtype=np.float32),  # a, b, c
                                                np.array([0, 0, 0.15*math.sin(step*2*math.pi)], dtype=np.float32))  # base_angle_321
                    adhere = 1

                elif self.mode == 5:  # 原地平移Z
                    c = - l2 * math.sin(theta2_ori) - l3 * math.sin(theta2_ori + theta3_ori)  # 需要计算
                    theta = self.backward_world(x_w_0, beta,
                                                np.array([0, 0, 20*math.sin(step*2*math.pi)+c], dtype=np.float32),  # a, b, c
                                                np.array([0, 0, 0], dtype=np.float32))  # base_angle_321
                    adhere = 1

                elif self.mode >= 6:  # 原地平移XY
                    
                    c = - l2 * math.sin(theta2_ori) - l3 * math.sin(theta2_ori + theta3_ori)  # 需要计算

                    r = 30

                    if self.mode == 6:
                        theta = self.backward_world(x_w_0, beta,
                                                    np.array([step*r*math.cos(step*2*math.pi), step*r*math.sin(step*2*math.pi), c], dtype=np.float32),  # a, b, c
                                                    np.array([0, 0, 0], dtype=np.float32))  # base_angle_321
                    if self.mode >= 7:
                        theta = self.backward_world(x_w_0, beta,
                                                    np.array([r*math.cos(step*2*math.pi), r*math.sin(step*2*math.pi), c], dtype=np.float32),  # a, b, c
                                                    np.array([0, 0, 0], dtype=np.float32))  # base_angle_321        
                
                    adhere = 1
                    

                # theta[2] = -90.0*math.pi/180.0 - theta[1]
                ctrl[i * 7 + 0] = theta[0]
                ctrl[i * 7 + 1] = theta[1]
                ctrl[i * 7 + 2] = theta[2]
                ctrl[i * 7 + 6] = adhere

                d.ctrl[i * 7 + 0] = theta[0]
                d.ctrl[i * 7 + 1] = theta[1]
                d.ctrl[i * 7 + 2] = theta[2]
                d.ctrl[i * 7 + 6] = adhere               

                # Rudimentary time keeping, will drift relative to wall clock.
                time_until_next_step = 0.01 - (time.time() - current)
                if time_until_next_step > 0:
                    time.sleep(time_until_next_step)

            ## -----------------------------------------------------------------------
            ctrl_24 = [ctrl[0]/RAD, ctrl[1]/RAD, ctrl[2]/RAD, 0/RAD, 
                       ctrl[0+7]/RAD, ctrl[1+7]/RAD, ctrl[2+7]/RAD, 0/RAD, 
                       ctrl[0+14]/RAD, ctrl[1+14]/RAD, ctrl[2+14]/RAD, 0/RAD, 
                       ctrl[0+21]/RAD, ctrl[1+21]/RAD, ctrl[2+21]/RAD, 0/RAD, 
                       ctrl[0+28]/RAD, ctrl[1+28]/RAD, ctrl[2+28]/RAD, 0/RAD, 
                       ctrl[0+35]/RAD, ctrl[1+35]/RAD, ctrl[2+35]/RAD, 0/RAD ]
            
            self.ctrl_signal.emit(ctrl_24)

            ## mujoco
            mujoco.mj_step(m, d)

            with viewer.lock():
                viewer.opt.flags[mujoco.mjtVisFlag.mjVIS_CONTACTPOINT] = int(d.time % 2)

            # Pick up changes to the physics state, apply perturbations, update options from GUI.
            viewer.sync()


    def rotate_z(self, theta):
        R = np.eye(3, 3, dtype=np.float32)
        R[0, 0] = math.cos(theta)
        R[1, 1] = math.cos(theta)
        R[0, 1] = -math.sin(theta)
        R[1, 0] = math.sin(theta)
        return R


    def Td_xyz(self, a, b, c):
        T = np.eye(4, 4, dtype=np.float32)
        T[0, 3] = a  # 这里要确认正负
        T[1, 3] = b  # 这里要确认正负
        T[2, 3] = c  # 这里要确认正负
        return T


    def Tr_x(self, theta):
        T = np.eye(4, 4, dtype=np.float32)
        T[1, 1] = math.cos(theta)
        T[2, 2] = math.cos(theta)
        T[1, 2] = -math.sin(theta)
        T[2, 1] = math.sin(theta)
        return T


    def Tr_y(self, theta):
        T = np.eye(4, 4, dtype=np.float32)
        T[0, 0] = math.cos(theta)
        T[2, 2] = math.cos(theta)
        T[0, 2] = math.sin(theta)
        T[2, 0] = -math.sin(theta)
        return T


    def Tr_z(self, theta):
        T = np.eye(4, 4, dtype=np.float32)
        T[0, 0] = math.cos(theta)
        T[1, 1] = math.cos(theta)
        T[0, 1] = -math.sin(theta)
        T[1, 0] = math.sin(theta)
        return T


    def forward_base(self, theta, beta):
        l0 = self.l0
        l1 = self.l1
        l2 = self.l2
        l3 = self.l3
        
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


    def forward_world(self, theta, beta):  #, base_tran_abc, base_angle_321):
 
        l0 = self.l0
        l1 = self.l1
        l2 = self.l2
        l3 = self.l3

        a = 0
        b = 0
        c = -l2*math.sin(theta[1]) - l3*math.sin(theta[1] + theta[2]) # 需要计算

        alpha_w = 0
        beta_w = 0
        gama_w = 0

        pw = self.Td_xyz(a, b, c) @ self.Tr_z(gama_w) @ self.Tr_y(beta_w) @ self.Tr_x(alpha_w) @ self.forward_base(theta, beta)
        return pw


    def backward_world(self, pw, beta, base_tran_abc, base_angle_321):

        l0 = self.l0
        l1 = self.l1
        l2 = self.l2
        l3 = self.l3

        a = base_tran_abc[0]
        b = base_tran_abc[1]
        c = base_tran_abc[2]
        alpha_w = base_angle_321[2]
        beta_w = base_angle_321[1]
        gama_w = base_angle_321[0]

        T_w_b = self.Td_xyz(a, b, c) @ self.Tr_z(gama_w) @ self.Tr_y(beta_w) @ self.Tr_x(alpha_w)
        pb = np.linalg.inv(T_w_b) @ pw

        return self.backward_base(pb, beta)


    def backward_base(self, x, beta):


        l0 = self.l0
        l1 = self.l1
        l2 = self.l2
        l3 = self.l3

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

