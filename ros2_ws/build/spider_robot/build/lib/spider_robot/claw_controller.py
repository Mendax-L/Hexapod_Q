import time
import numpy as np
import math

from PyQt5.QtCore import pyqtSignal, QObject, Qt
from time import sleep

from PyQt5.QtCore import QThread, pyqtSignal


class claw_controller(QThread):
    # 自定义信号，用于与主线程通信
    # progress_signal = pyqtSignal(int)
    # finished_signal = pyqtSignal(str)

    ctrl_signal = pyqtSignal(list)

    l0 = 33.0 * math.sqrt(3)
    l1 = 60.0
    l2 = 135.0
    l3 = 199.85

    # def run(self):
    #     # 这里是耗时操作
    #     for i in range(1, 101):
    #         print(i)
    #         time.sleep(0.1)  # 模拟耗时操作
    #         # self.progress_signal.emit(i)  # 发送进度信号
            
    #     # self.finished_signal.emit("任务完成")  # 发送完成信号
    
    def run(self):

        l0 = self.l0
        l1 = self.l1
        l2 = self.l2
        l3 = self.l3

        RAD = math.pi/180.0
        offset = 0 # 30
        theta1_ori = np.array([offset, 0, -offset, offset, 0, -offset], dtype=np.float32)*RAD

        theta2_ori = -45*RAD
        theta3_ori = -45*RAD

        START = time.time()
        start = time.time()

        condition = np.array([0, 1, 0, 1, 0, 1], dtype=np.float32)

        mode = 1

        while True:

            print(time.time())

            current = time.time()

            TT = 3  # 半周期

            if current > start + TT:
                print(start, current)
                start = start + TT
                condition = np.array([1, 1, 1, 1, 1, 1], dtype=np.float32) - condition

            step = (current - start) / TT

            ctrl = np.array([0, -np.pi / 3, -np.pi / 6, 0, 0, 0, 1,
                            0, -np.pi / 3, -np.pi / 6, 0, 0, 0, 1,
                            0, -np.pi / 3, -np.pi / 6, 0, 0, 0, 1,
                            0, -np.pi / 3, -np.pi / 6, 0, 0, 0, 1,
                            0, -np.pi / 3, -np.pi / 6, 0, 0, 0, 1,
                            0, -np.pi / 3, -np.pi / 6, 0, 0, 0, 1,])
            
            for i in [0, 1, 2, 3, 4, 5]:

                beta = (30.0 + i * 60.0) * RAD
                x_b_0 = self.forward_base(np.array([theta1_ori[i], theta2_ori, theta3_ori]), beta)
                x_b = x_b_0
                x_w_0 = self.forward_world(np.array([theta1_ori[i], theta2_ori, theta3_ori]), beta)

                # 平移
                if mode == 0:
                    dx = 10.0
                    dy = 0.0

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
                elif mode == 1:
                    # 摆动相
                    d_theta = -30.0*math.pi/180.0

                    if condition[i] > 0.5:
                        x_b = self.rotate_z(-0.5*d_theta + d_theta*step)@x_b_0[0:3] + np.array([0.0, 0.0, 50*math.sin(math.pi*step)], dtype=np.float32)
                        theta = self.backward_base(x_b, beta)
                        adhere = 0

                    # 支撑相
                    else:
                        x_b = self.rotate_z(0.5*d_theta - d_theta*step)@x_b_0[0:3]
                        theta = self.backward_base(x_b, beta)
                        adhere = 1

                elif mode == 2:  # 原地旋转Z轴
                    c = - l2 * math.sin(theta1_ori[1]) - l3 * math.sin(theta2_ori + theta3_ori)  # 需要计算
                    theta = self.backward_world(x_w_0, beta,
                                                np.array([0, 0, c], dtype=np.float32),  # a, b, c
                                                np.array([0.3*math.sin(step*2*math.pi), 0, 0], dtype=np.float32))  # base_angle_321
                    adhere = 1

                elif mode == 3:  # 原地旋转Y轴
                    c = - l2 * math.sin(theta1_ori[1]) - l3 * math.sin(theta2_ori + theta3_ori)  # 需要计算
                    theta = self.backward_world(x_w_0, beta,
                                                np.array([0, 0, c], dtype=np.float32),  # a, b, c
                                                np.array([0, 0.15*math.sin(step*2*math.pi), 0], dtype=np.float32))  # base_angle_321
                    adhere = 1

                elif mode == 4:  # 原地旋转X轴
                    c = - l2 * math.sin(theta1_ori[1]) - l3 * math.sin(theta2_ori + theta3_ori)  # 需要计算
                    theta = self.backward_world(x_w_0, beta,
                                                np.array([0, 0, c], dtype=np.float32),  # a, b, c
                                                np.array([0, 0, 0.15*math.sin(step*2*math.pi)], dtype=np.float32))  # base_angle_321
                    adhere = 1

                elif mode == 5:  # 原地平移XY
                    c = - l2 * math.sin(theta1_ori[1]) - l3 * math.sin(theta2_ori + theta3_ori)  # 需要计算
                    theta = self.backward_world(x_w_0, beta,
                                                np.array([30*math.cos(step*2*math.pi), 30*math.sin(step*2*math.pi), c], dtype=np.float32),  # a, b, c
                                                np.array([0, 0, 0], dtype=np.float32))  # base_angle_321
                    adhere = 1

                elif mode == 6:  # 原地平移Z
                    c = - l2 * math.sin(theta1_ori[1]) - l3 * math.sin(theta2_ori + theta3_ori)  # 需要计算
                    theta = self.backward_world(x_w_0, beta,
                                                np.array([0, 0, 20*math.sin(step*2*math.pi)+c], dtype=np.float32),  # a, b, c
                                                np.array([0, 0, 0], dtype=np.float32))  # base_angle_321
                    adhere = 1

                # theta[2] = -90.0*math.pi/180.0 - theta[1]
                ctrl[i * 7 + 0] = theta[0]
                ctrl[i * 7 + 1] = theta[1]
                ctrl[i * 7 + 2] = theta[2]
                ctrl[i * 7 + 6] = adhere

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

            print(ctrl_24[0:3])

  
