import threading
import random

import pyqtgraph as pg

import rclpy
from rclpy.node import Node

from std_msgs.msg import String
from std_msgs.msg import ByteMultiArray, Int16, Float32MultiArray
from motor_interfaces.msg import MotorPowerCmd, MotorCmd, MiniMotorCmd, PwmMotorCmd

import sys
from PyQt5.QtWidgets import QMainWindow, QApplication, QLabel, QTableWidgetItem
from PyQt5.QtCore import pyqtSignal, QObject, Qt
from PyQt5.QtCore import QEvent
from PyQt5 import QtCore
from Ui_spider import Ui_MainWindow
from time import sleep

from PyQt5.QtCore import QThread, pyqtSignal
from PyQt5.QtWidgets import QPushButton, QVBoxLayout, QWidget, QHeaderView

import time
import numpy as np

from motion_model import spider_worker, spider_rod_climb
from motion_model_manipulation import spider_manipulation_worker
from motion_model_stick import spider_stick_worker

## ----------------------------------------------------------------------------------------------------------------------------
## Publisher
## ----------------------------------------------------------------------------------------------------------------------------
class MinimalPublisher(Node):
    
    def __init__(self):
        super().__init__('main_interface_pub')
        self.publisher_powerCmd = self.create_publisher(MotorPowerCmd, 'power_command', 10) # 控制电源开关
        self.publisher_motorCmd = self.create_publisher(MotorCmd, 'leg_servo_joint_cmd', 10) # 控制腿部关节角度（前三个关节，舵机）
        self.publisher_minimotorCmd = self.create_publisher(MiniMotorCmd, 'leg_end_joint_cmd', 10)  # 控制腿部关节角度（第四个关节）
        self.publisher_claw_info = self.create_publisher(Int16, 'claw_info_id_l', 10)
        self.publisher_claw_press_info = self.create_publisher(Int16, 'claw_press_id_l', 10)
        self.publisher_claw_pwm = self.create_publisher(PwmMotorCmd, 'pwm_servo_cmd', 10) # 控制末端执行器舵机(4个)
        self.publisher_claw_motor = self.create_publisher(MiniMotorCmd, 'claw_motor_cmd', 10) # 控制末端执行器舵机(4个)

    def get_claw_info(self, id):
        msg = Int16()
        msg.data = id
        self.publisher_claw_info.publish(msg)
    
    def get_claw_press_info(self, id):
        msg = Int16()
        msg.data = id
        self.publisher_claw_press_info.publish(msg)

    # [下位机控制板]腿部和末端执行器供电控制
    def powerOn(self, check):
        msg = MotorPowerCmd()
        msg.close_cmd_1 = check[0]
        msg.close_cmd_2 = check[1]
        msg.close_cmd_3 = check[2]
        msg.close_cmd_4 = check[3]
        msg.close_cmd_5 = check[4]
        msg.close_cmd_6 = check[5]
        msg.close_cmd_7 = check[6]
        msg.close_cmd_8 = check[7]
        msg.close_cmd_9 = check[8]
        msg.close_cmd_10 = check[9]
        msg.close_cmd_11 = check[10]
        msg.close_cmd_12 = check[11]
        self.publisher_powerCmd.publish(msg)

    # 控制机器人腿部前3个关节
    def leg_servo_joint_cmd(self, id, value, speed, checked):

        if checked is True:

            msg = MotorCmd()

            # speed = 100

            if type(id) is list:

                for i in range(len(id)):
                    if id[i] in [3, 7, 11, 15, 19, 23]:
                        value[i] = -value[i]

                msg.id_list = id            
                msg.angle_list = [4096.0/360.0*(x+180.0) for x in value]
                msg.speed_list = [1.0*x for x in speed]

                self.publisher_motorCmd.publish(msg)

            else:
                if id in [3, 7, 11, 15, 19, 23]:
                    value  = -value # 向上为正
            
                msg.id_list = [id]
                msg.angle_list = [4096.0/360.0*(value+180.0)]
                msg.speed_list = [1.0*speed]
                self.publisher_motorCmd.publish(msg)

    # 控制机器人腿部第4个关节
    def leg_end_joint_cmd(self, id, angle, speed, checked):

        if checked is True:
        
            msg = MiniMotorCmd()
            msg.mode = 0 # 模式设置，mode=0为多圈位置指令（带速度项），mode=1为转矩闭环指令
            msg.id = id
            msg.angle = -angle*100 # 转动方向
            msg.speed = speed*100
            self.publisher_minimotorCmd.publish(msg)
            sleep(0.01)

    def claw_motor_cmd(self, id, mode, angle, speed, iq):
        msg = MiniMotorCmd()
        msg.mode = mode # 模式设置，mode=0为多圈位置指令（带速度项），mode=1为转矩闭环指令
        msg.id = id
        msg.angle = -angle*100 # 转动方向
        msg.speed = speed*100
        msg.iq = iq
        self.publisher_claw_motor.publish(msg)
        sleep(0.01)

    def pwm_motor_cmd(self, claw_id, pwm_id, value):
        msg = PwmMotorCmd()
        msg.id = claw_id
        msg.motion = pwm_id
        msg.pwm = value
        self.publisher_claw_pwm.publish(msg)
        sleep(0.01)


## ----------------------------------------------------------------------------------------------------------------------------
## Subscriber
## ----------------------------------------------------------------------------------------------------------------------------
class MinimalSubscriber(Node):
    
    def __init__(self, window):
        super().__init__('main_interface_sub')
        
        self.window = window

        self.sub_slave_ttc = self.create_subscription(ByteMultiArray, 'slave_ttc_data', self.callback_slave_ttc, 10)
        self.sub_claw_info = self.create_subscription(Float32MultiArray, 'claw_ttc_data', self.callback_claw_ttc, 10)
        self.sub_claw_press = self.create_subscription(Float32MultiArray, 'claw_press_data', self.callback_claw_press, 10)

    def callback_claw_ttc(self, msg):
        # self.get_logger().info('I heard: "%s"' % msg.data)
        col = int(msg.data[0]) - 1
        # self.window.tableWidget_ttc_foot.setItem(0, col, QTableWidgetItem(f"{msg.data[0]:.0f}"))
        self.window.tableWidget_ttc_foot.setItem(1, col, QTableWidgetItem(f"{msg.data[1]:.2f}"))
        self.window.tableWidget_ttc_foot.setItem(2, col, QTableWidgetItem(f"{msg.data[2]:.2f}"))
        self.window.tableWidget_ttc_foot.setItem(3, col, QTableWidgetItem(f"{msg.data[3]:.2f}"))
        self.window.tableWidget_ttc_foot.setItem(4, col, QTableWidgetItem(f"{msg.data[4]:.2f}"))
        self.window.tableWidget_ttc_foot.setItem(5, col, QTableWidgetItem(f"{msg.data[5]:.2f}"))
        self.window.tableWidget_ttc_foot.setItem(6, col, QTableWidgetItem(f"{msg.data[6]:.2f}"))

    def callback_claw_press(self, msg):
        # self.get_logger().info('I heard: "%s"' % msg.data)
        col = int(msg.data[0]) - 1
        # self.window.tableWidget_press_foot.setItem(0, col, QTableWidgetItem(f"{msg.data[0]:.0f}"))
        self.window.tableWidget_press_foot.setItem(1, col, QTableWidgetItem(f"{msg.data[1]:.2f}"))
        self.window.tableWidget_press_foot.setItem(2, col, QTableWidgetItem(f"{msg.data[2]:.2f}"))
        self.window.tableWidget_press_foot.setItem(3, col, QTableWidgetItem(f"{msg.data[3]:.2f}"))
        self.window.tableWidget_press_foot.setItem(4, col, QTableWidgetItem(f"{msg.data[4]:.2f}"))
        self.window.tableWidget_press_foot.setItem(5, col, QTableWidgetItem(f"{msg.data[5]:.2f}"))
        self.window.tableWidget_press_foot.setItem(6, col, QTableWidgetItem(f"{msg.data[6]:.2f}"))

        if self.window.spinBox_foot_id_press_info.value() == int(msg.data[0]):
            self.window.update_plot_draw(msg.data)

    def callback_slave_ttc(self, msg):
        # self.get_logger().info('I heard: "%s"' % msg.data)
        for row in range(26):
            start = 2 * row + 5
            end = start + 2
            bytes_slice = msg.data[start:end]
            reversed_bytes = bytes_slice[::-1]
            value = int.from_bytes(b''.join(reversed_bytes), byteorder='little', signed=False)*0.001
            self.window.signal_update_value.emit(value, row)

## ----------------------------------------------------------------------------------------------------------------------------
## Window
## ----------------------------------------------------------------------------------------------------------------------------
class MyWindow(QMainWindow, Ui_MainWindow):
    
    signal_clicked = pyqtSignal()
    signal_update_value = pyqtSignal(float, int)

    signal_minimotorCmd = pyqtSignal(int)

    def __init__(self, publisher_node):
        super(MyWindow,self).__init__()
        self.setupUi(self)

        # 避免箭头控制不了滑条
        # self.tabWidget.setFocusPolicy(Qt.NoFocus)

        ## gridLayout_graph
        self.graph_widget = pg.PlotWidget()
        self.widget_graph.layout().addWidget(self.graph_widget)  # 确保 graphContainer 有布局

        # 配置图表样式s
        self.graph_widget.setBackground('w')
        self.graph_widget.setTitle("薄膜压力传感器数据", color='k', size='12pt')
        self.graph_widget.showGrid(x=True, y=True, alpha=0.3)
        self.graph_widget.setLabel("left", "压力值(N)")
        self.graph_widget.setLabel("bottom", "时间(s)")
        self.graph_widget.addLegend()
        # 初始化数据曲线
        self.curve1 = self.graph_widget.plot(pen=pg.mkPen('b', width=2), name="传感器-1")
        self.curve2 = self.graph_widget.plot(pen=pg.mkPen('r', width=2), name="传感器-2")
        self.curve3 = self.graph_widget.plot(pen=pg.mkPen('k', width=2), name="传感器-3")
        self.curve4 = self.graph_widget.plot(pen=pg.mkPen('b', width=2, style=Qt.DashLine), name="传感器-4")
        self.curve5 = self.graph_widget.plot(pen=pg.mkPen('r', width=2, style=Qt.DashLine), name="传感器-5")
        self.curve6 = self.graph_widget.plot(pen=pg.mkPen('k', width=2, style=Qt.DashLine), name="传感器-6")
        self.graph_widget.addLegend()
        self.x = np.arange(0, 10, 0.1)
        self.y1 = np.zeros(100)
        self.y2 = np.zeros(100)
        self.y3 = np.zeros(100)
        self.y4 = np.zeros(100)
        self.y5 = np.zeros(100)
        self.y6 = np.zeros(100)

        # 定时器更新数据
        self.timer = QtCore.QTimer()
        self.timer.timeout.connect(self.update_plot)
        self.timer.start(200)

        # 
        self.pushButton_start_task.clicked.connect(self.start_task_various_motion)
        self.pushButton_start_rod_climb.clicked.connect(self.start_rod_climb)
        self.pushButton_start_manipulation.clicked.connect(self.start_manipulation)
        self.pushButton_start_stick.clicked.connect(self.start_stick)

        self.tableWidget_ttc_mainboard.setColumnCount(3);
        self.tableWidget_ttc_mainboard.setRowCount(13);
        self.tableWidget_ttc_mainboard.setHorizontalHeaderLabels(["主控板参数", "电压（V）", "电流（A）"]) # 设置表头
        self.tableWidget_ttc_mainboard.setAlternatingRowColors(True)
        header = self.tableWidget_ttc_mainboard.horizontalHeader()
        header.setSectionResizeMode(QHeaderView.Stretch)
        # self.tableWidget_ttc_mainboard.verticalHeader().setVisible(False)

        # name = [["关节电压-左前", "V"], ["关节电压-左中", "V"], ["关节电压-左后", "V"], ["关节电压-右前", "V"], ["关节电压-右中", "V"], ["关节电压-右后", "V"],
        #         ["执行器电压-左前", "V"], ["执行器电压-左中", "V"], ["执行器电压-左后", "V"], ["执行器电压-右前", "V"], ["执行器电压-右中", "V"], ["执行器电压-右后", "V"],
        #         ["电压-Orin NX", "V"],
        #         ["关节电流-左前", "A"], ["关节电流-左中", "A"], ["关节电流-左后", "A"], ["关节电流-右前", "A"], ["关节电流-右中", "A"], ["关节电流-右后", "A"],
        #         ["执行器电流-左前", "A"], ["执行器电流-左中", "A"], ["执行器电流-左后", "A"], ["执行器电流-右前", "A"], ["执行器电流-右中", "A"], ["执行器电流-右后", "A"],
        #         ["电流-Orin NX", "A"]];

        name = ["左前-执行器", "左中-执行器", "左后-执行器", "右前-执行器", "右中-执行器", "右后-执行器",
                "左前-关节", "左中-关节", "左后-关节", "右前-关节", "右中-关节", "右后-关节",
                "攀爬机器人NX控制板"];
        
        for row in range(13):
            item = QTableWidgetItem(name[row])
            item.setTextAlignment(Qt.AlignHCenter | Qt.AlignVCenter)  # 水平和垂直居中[1,4](@ref)
            self.tableWidget_ttc_mainboard.setItem(row, 0, item)
            
        self.tableWidget_ttc_foot.setColumnCount(6);
        self.tableWidget_ttc_foot.setRowCount(7);
        self.tableWidget_ttc_foot.setVerticalHeaderLabels(["id", "舵机电流（A）", "夹爪电机电流（A）", "舵机电压（V）", "夹爪电机电压（V）", "内部温度（度）", "外部温度（度）"]) # 设置表头
        self.tableWidget_ttc_foot.setItem(0, 0, QTableWidgetItem('左前'));
        self.tableWidget_ttc_foot.setItem(0, 1, QTableWidgetItem('左中'));
        self.tableWidget_ttc_foot.setItem(0, 2, QTableWidgetItem('左后'));
        self.tableWidget_ttc_foot.setItem(0, 3, QTableWidgetItem('右后'));
        self.tableWidget_ttc_foot.setItem(0, 4, QTableWidgetItem('右中'));
        self.tableWidget_ttc_foot.setItem(0, 5, QTableWidgetItem('右前'));
        self.tableWidget_ttc_foot.setAlternatingRowColors(True)
        header = self.tableWidget_ttc_foot.horizontalHeader()
        header.setSectionResizeMode(QHeaderView.Stretch)

        self.tableWidget_press_foot.setColumnCount(6);
        self.tableWidget_press_foot.setRowCount(7);
        self.tableWidget_press_foot.setVerticalHeaderLabels(["id", "压力传感-1(N)          ", "压力传感-2(N)", "压力传感-3(N)", "压力传感-4(N)", "压力传感-5(N)", "压力传感-6(N)"]) # 设置表头
        self.tableWidget_press_foot.setItem(0, 0, QTableWidgetItem('左前'));
        self.tableWidget_press_foot.setItem(0, 1, QTableWidgetItem('左中'));
        self.tableWidget_press_foot.setItem(0, 2, QTableWidgetItem('左后'));
        self.tableWidget_press_foot.setItem(0, 3, QTableWidgetItem('右后'));
        self.tableWidget_press_foot.setItem(0, 4, QTableWidgetItem('右中'));
        self.tableWidget_press_foot.setItem(0, 5, QTableWidgetItem('右前'));
        self.tableWidget_press_foot.setAlternatingRowColors(True)
        header = self.tableWidget_press_foot.horizontalHeader()
        header.setSectionResizeMode(QHeaderView.Stretch)
        
        self.horizontalSlider_leg_01.valueChanged.connect(self.doubleSpinBox_leg_01.setValue)
        self.horizontalSlider_leg_02.valueChanged.connect(self.doubleSpinBox_leg_02.setValue)
        self.horizontalSlider_leg_03.valueChanged.connect(self.doubleSpinBox_leg_03.setValue)
        self.horizontalSlider_leg_04.valueChanged.connect(self.doubleSpinBox_leg_04.setValue)
        self.horizontalSlider_leg_05.valueChanged.connect(self.doubleSpinBox_leg_05.setValue)
        self.horizontalSlider_leg_06.valueChanged.connect(self.doubleSpinBox_leg_06.setValue)
        self.horizontalSlider_leg_07.valueChanged.connect(self.doubleSpinBox_leg_07.setValue)
        self.horizontalSlider_leg_08.valueChanged.connect(self.doubleSpinBox_leg_08.setValue)
        self.horizontalSlider_leg_09.valueChanged.connect(self.doubleSpinBox_leg_09.setValue)
        self.horizontalSlider_leg_10.valueChanged.connect(self.doubleSpinBox_leg_10.setValue)
        self.horizontalSlider_leg_11.valueChanged.connect(self.doubleSpinBox_leg_11.setValue)
        self.horizontalSlider_leg_12.valueChanged.connect(self.doubleSpinBox_leg_12.setValue)
        self.horizontalSlider_leg_13.valueChanged.connect(self.doubleSpinBox_leg_13.setValue)
        self.horizontalSlider_leg_14.valueChanged.connect(self.doubleSpinBox_leg_14.setValue)
        self.horizontalSlider_leg_15.valueChanged.connect(self.doubleSpinBox_leg_15.setValue)
        self.horizontalSlider_leg_16.valueChanged.connect(self.doubleSpinBox_leg_16.setValue)
        self.horizontalSlider_leg_17.valueChanged.connect(self.doubleSpinBox_leg_17.setValue)
        self.horizontalSlider_leg_18.valueChanged.connect(self.doubleSpinBox_leg_18.setValue)
        self.horizontalSlider_leg_19.valueChanged.connect(self.doubleSpinBox_leg_19.setValue)
        self.horizontalSlider_leg_20.valueChanged.connect(self.doubleSpinBox_leg_20.setValue)
        self.horizontalSlider_leg_21.valueChanged.connect(self.doubleSpinBox_leg_21.setValue)
        self.horizontalSlider_leg_22.valueChanged.connect(self.doubleSpinBox_leg_22.setValue)
        self.horizontalSlider_leg_23.valueChanged.connect(self.doubleSpinBox_leg_23.setValue)
        self.horizontalSlider_leg_24.valueChanged.connect(self.doubleSpinBox_leg_24.setValue)
        self.horizontalSlider_leg_all_01.valueChanged.connect(self.doubleSpinBox_leg_all_01.setValue)
        self.horizontalSlider_leg_all_02.valueChanged.connect(self.doubleSpinBox_leg_all_02.setValue)
        self.horizontalSlider_leg_all_03.valueChanged.connect(self.doubleSpinBox_leg_all_03.setValue)
        self.horizontalSlider_leg_all_04.valueChanged.connect(self.doubleSpinBox_leg_all_04.setValue)

        self.horizontalSlider_leg_10_nianfu.valueChanged.connect(self.doubleSpinBox_leg_10_nianfu.setValue)


        self.doubleSpinBox_leg_01.valueChanged.connect(lambda val: self.horizontalSlider_leg_01.setValue(int(val)))
        self.doubleSpinBox_leg_02.valueChanged.connect(lambda val: self.horizontalSlider_leg_02.setValue(int(val)))
        self.doubleSpinBox_leg_03.valueChanged.connect(lambda val: self.horizontalSlider_leg_03.setValue(int(val)))
        self.doubleSpinBox_leg_04.valueChanged.connect(lambda val: self.horizontalSlider_leg_04.setValue(int(val)))
        self.doubleSpinBox_leg_05.valueChanged.connect(lambda val: self.horizontalSlider_leg_05.setValue(int(val)))
        self.doubleSpinBox_leg_06.valueChanged.connect(lambda val: self.horizontalSlider_leg_06.setValue(int(val)))
        self.doubleSpinBox_leg_07.valueChanged.connect(lambda val: self.horizontalSlider_leg_07.setValue(int(val)))
        self.doubleSpinBox_leg_08.valueChanged.connect(lambda val: self.horizontalSlider_leg_08.setValue(int(val)))
        self.doubleSpinBox_leg_09.valueChanged.connect(lambda val: self.horizontalSlider_leg_09.setValue(int(val)))
        self.doubleSpinBox_leg_10.valueChanged.connect(lambda val: self.horizontalSlider_leg_10.setValue(int(val)))
        self.doubleSpinBox_leg_11.valueChanged.connect(lambda val: self.horizontalSlider_leg_11.setValue(int(val)))
        self.doubleSpinBox_leg_12.valueChanged.connect(lambda val: self.horizontalSlider_leg_12.setValue(int(val)))
        self.doubleSpinBox_leg_13.valueChanged.connect(lambda val: self.horizontalSlider_leg_13.setValue(int(val)))
        self.doubleSpinBox_leg_14.valueChanged.connect(lambda val: self.horizontalSlider_leg_14.setValue(int(val)))
        self.doubleSpinBox_leg_15.valueChanged.connect(lambda val: self.horizontalSlider_leg_15.setValue(int(val)))
        self.doubleSpinBox_leg_16.valueChanged.connect(lambda val: self.horizontalSlider_leg_16.setValue(int(val)))
        self.doubleSpinBox_leg_17.valueChanged.connect(lambda val: self.horizontalSlider_leg_17.setValue(int(val)))
        self.doubleSpinBox_leg_18.valueChanged.connect(lambda val: self.horizontalSlider_leg_18.setValue(int(val)))
        self.doubleSpinBox_leg_19.valueChanged.connect(lambda val: self.horizontalSlider_leg_19.setValue(int(val)))
        self.doubleSpinBox_leg_20.valueChanged.connect(lambda val: self.horizontalSlider_leg_20.setValue(int(val)))
        self.doubleSpinBox_leg_21.valueChanged.connect(lambda val: self.horizontalSlider_leg_21.setValue(int(val)))
        self.doubleSpinBox_leg_22.valueChanged.connect(lambda val: self.horizontalSlider_leg_22.setValue(int(val)))
        self.doubleSpinBox_leg_23.valueChanged.connect(lambda val: self.horizontalSlider_leg_23.setValue(int(val)))
        self.doubleSpinBox_leg_24.valueChanged.connect(lambda val: self.horizontalSlider_leg_24.setValue(int(val)))
        self.doubleSpinBox_leg_all_01.valueChanged.connect(lambda val: self.horizontalSlider_leg_all_01.setValue(int(val)))
        self.doubleSpinBox_leg_all_02.valueChanged.connect(lambda val: self.horizontalSlider_leg_all_02.setValue(int(val)))
        self.doubleSpinBox_leg_all_03.valueChanged.connect(lambda val: self.horizontalSlider_leg_all_03.setValue(int(val)))
        self.doubleSpinBox_leg_all_04.valueChanged.connect(lambda val: self.horizontalSlider_leg_all_04.setValue(int(val)))
        
        self.doubleSpinBox_leg_10_nianfu.valueChanged.connect(lambda val: self.horizontalSlider_leg_10_nianfu.setValue(int(val)))


        self.doubleSpinBox_pwm_1.valueChanged.connect(lambda val: self.horizontalSlider_pwm_1.setValue(int(val)))
        self.doubleSpinBox_pwm_2.valueChanged.connect(lambda val: self.horizontalSlider_pwm_2.setValue(int(val)))
        self.doubleSpinBox_pwm_3.valueChanged.connect(lambda val: self.horizontalSlider_pwm_3.setValue(int(val)))
        self.doubleSpinBox_pwm_4.valueChanged.connect(lambda val: self.horizontalSlider_pwm_4.setValue(int(val)))
        self.horizontalSlider_pwm_1.valueChanged.connect(self.doubleSpinBox_pwm_1.setValue)
        self.horizontalSlider_pwm_2.valueChanged.connect(self.doubleSpinBox_pwm_2.setValue)
        self.horizontalSlider_pwm_3.valueChanged.connect(self.doubleSpinBox_pwm_3.setValue)
        self.horizontalSlider_pwm_4.valueChanged.connect(self.doubleSpinBox_pwm_4.setValue)

        # 原地移动插拔控制
        self.horizontalSlider_dx.valueChanged.connect(self.doubleSpinBox_motion_dx.setValue)
        self.doubleSpinBox_motion_dx.valueChanged.connect(lambda val: self.horizontalSlider_dx.setValue(int(val)))
        self.horizontalSlider_dy.valueChanged.connect(self.doubleSpinBox_motion_dy.setValue)
        self.doubleSpinBox_motion_dy.valueChanged.connect(lambda val: self.horizontalSlider_dy.setValue(int(val)))
        self.horizontalSlider_dz.valueChanged.connect(self.doubleSpinBox_motion_dz.setValue)
        self.doubleSpinBox_motion_dz.valueChanged.connect(lambda val: self.horizontalSlider_dz.setValue(int(val)))
        self.horizontalSlider_rx.valueChanged.connect(self.doubleSpinBox_motion_rx.setValue)
        self.doubleSpinBox_motion_rx.valueChanged.connect(lambda val: self.horizontalSlider_rx.setValue(int(val)))
        self.horizontalSlider_ry.valueChanged.connect(self.doubleSpinBox_motion_ry.setValue)
        self.doubleSpinBox_motion_ry.valueChanged.connect(lambda val: self.horizontalSlider_ry.setValue(int(val)))
        self.horizontalSlider_rz.valueChanged.connect(self.doubleSpinBox_motion_rz.setValue)
        self.doubleSpinBox_motion_rz.valueChanged.connect(lambda val: self.horizontalSlider_rz.setValue(int(val)))


        self.signal_update_value.connect(self.update_value_display)

        self.publisherNode = publisher_node

    ###########################
    def event(self, event):
        if event.type() == QEvent.KeyPress:

            is_shift_pressed = event.modifiers() & Qt.ShiftModifier

            # 当shift按下时
            if is_shift_pressed:
                if event.key() == Qt.Key_W:
                    slider = self.horizontalSlider_leg_02
                    slider.setValue(slider.value() + int((slider.maximum() - slider.minimum())/100.0))
                    return True
                elif event.key() == Qt.Key_S:
                    slider = self.horizontalSlider_leg_02
                    slider.setValue(slider.value() - int((slider.maximum() - slider.minimum())/100.0))
                    return True
                elif event.key() == Qt.Key_I:
                    slider = self.horizontalSlider_leg_03
                    slider.setValue(slider.value() + int((slider.maximum() - slider.minimum())/100.0))
                    return True
                elif event.key() == Qt.Key_K:
                    slider = self.horizontalSlider_leg_03
                    slider.setValue(slider.value() - int((slider.maximum() - slider.minimum())/100.0))
                    return True
            
            # 当shift未按下时
            else:
                if event.key() == Qt.Key_W:
                    slider = self.horizontalSlider_dx
                    slider.setValue(slider.value() + int((slider.maximum() - slider.minimum())/50.0))
                    return True
                elif event.key() == Qt.Key_S:
                    slider = self.horizontalSlider_dx
                    slider.setValue(slider.value() - int((slider.maximum() - slider.minimum())/50.0))
                    return True
                elif event.key() == Qt.Key_A:
                    slider = self.horizontalSlider_dy
                    slider.setValue(slider.value() - int((slider.maximum() - slider.minimum())/50.0))
                    return True
                elif event.key() == Qt.Key_D:
                    slider = self.horizontalSlider_dy
                    slider.setValue(slider.value() + int((slider.maximum() - slider.minimum())/50.0))
                    return True
                elif event.key() == Qt.Key_Q:
                    slider = self.horizontalSlider_dz
                    slider.setValue(slider.value() - int((slider.maximum() - slider.minimum())/50.0))
                    return True
                elif event.key() == Qt.Key_E:
                    slider = self.horizontalSlider_dz
                    slider.setValue(slider.value() + int((slider.maximum() - slider.minimum())/50.0))
                    return True
                elif event.key() == Qt.Key_I:
                    slider = self.horizontalSlider_ry
                    slider.setValue(slider.value() + int((slider.maximum() - slider.minimum())/50.0))
                    return True
                elif event.key() == Qt.Key_K:
                    slider = self.horizontalSlider_ry
                    slider.setValue(slider.value() - int((slider.maximum() - slider.minimum())/50.0))
                    return True
                elif event.key() == Qt.Key_J:
                    slider = self.horizontalSlider_rx
                    slider.setValue(slider.value() - int((slider.maximum() - slider.minimum())/50.0))
                    return True
                elif event.key() == Qt.Key_L:
                    slider = self.horizontalSlider_rx
                    slider.setValue(slider.value() + int((slider.maximum() - slider.minimum())/50.0))
                    return True
                elif event.key() == Qt.Key_U:
                    slider = self.horizontalSlider_rz
                    slider.setValue(slider.value() - int((slider.maximum() - slider.minimum())/50.0))
                    return True
                elif event.key() == Qt.Key_O:
                    slider = self.horizontalSlider_rz
                    slider.setValue(slider.value() + int((slider.maximum() - slider.minimum())/50.0))
                    return True

        return super().event(event)

    def update_plot(self):
        self.on_pushButton_press_info_clicked()
 
    def update_plot_draw(self, value):
        """动态更新图表数据"""
        self.y1 = np.roll(self.y1, -1)
        self.y2 = np.roll(self.y2, -1)
        self.y3 = np.roll(self.y3, -1)
        self.y4 = np.roll(self.y4, -1)
        self.y5 = np.roll(self.y5, -1)
        self.y6 = np.roll(self.y6, -1)
        self.y1[-1] = value[1]
        self.y2[-1] = value[2]
        self.y3[-1] = value[3]
        self.y4[-1] = value[4]
        self.y5[-1] = value[5]
        self.y6[-1] = value[6]
        self.curve1.setData(self.x, self.y1)
        self.curve2.setData(self.x, self.y2)
        self.curve3.setData(self.x, self.y3)
        self.curve4.setData(self.x, self.y4)
        self.curve5.setData(self.x, self.y5)
        self.curve6.setData(self.x, self.y6)

    def update_value_display(self, value, row):
        if 0 <= row < 26:
            if row < 13:
                self.tableWidget_ttc_mainboard.setItem(row, 1, QTableWidgetItem(f"{value:.2f}"));
            else:
                self.tableWidget_ttc_mainboard.setItem(row-13, 2, QTableWidgetItem(f"{value:.2f}"));

    def start_task_various_motion(self):
        self.worker = spider_worker()
        self.worker.ctrl_signal.connect(self.control_leg_local_motion)
        self.horizontalSlider_offset.valueChanged.connect(self.worker.set_offset)
        self.horizontalSlider_d_x.valueChanged.connect(self.worker.set_d_x)
        self.horizontalSlider_d_y.valueChanged.connect(self.worker.set_d_y)
        self.horizontalSlider_d_theta.valueChanged.connect(self.worker.set_d_theta)
        self.spinBox_motion_mode.valueChanged.connect(self.worker.set_mode)
        self.worker.start()
        self.worker.set_mode(self.spinBox_motion_mode.value())

    def start_rod_climb(self):
        self.worker = spider_rod_climb()
        self.worker.progress_signal.connect(self.rod_climb)
        self.worker.start()

    def start_manipulation(self):
        self.worker = spider_manipulation_worker()
        self.worker.ctrl_signal.connect(self.control_leg_manipulation)
        self.horizontalSlider_dx.valueChanged.connect(self.worker.set_dx)
        self.horizontalSlider_dy.valueChanged.connect(self.worker.set_dy)
        self.horizontalSlider_dz.valueChanged.connect(self.worker.set_dz)
        self.horizontalSlider_rx.valueChanged.connect(self.worker.set_rx)
        self.horizontalSlider_ry.valueChanged.connect(self.worker.set_ry)
        self.horizontalSlider_rz.valueChanged.connect(self.worker.set_rz)
        self.worker.start()
        
        v = [-70, 70, 50, 50]
        self.publisherNode.leg_servo_joint_cmd([2, 3, 22, 23], 
                                               [v[0], v[1], v[2], v[3]], 
                                               [200]*18, True)
        self.horizontalSlider_leg_02.setValue(v[0])
        self.horizontalSlider_leg_03.setValue(v[1])
        self.horizontalSlider_leg_22.setValue(v[2])
        self.horizontalSlider_leg_23.setValue(v[3])

        self.checkBox_physical.setChecked(True)

    def start_stick(self):
        self.worker = spider_stick_worker()
        self.worker.ctrl_signal.connect(self.control_stick)
        self.horizontalSlider_dx.valueChanged.connect(self.worker.set_dx)
        self.horizontalSlider_dy.valueChanged.connect(self.worker.set_dy)
        self.horizontalSlider_dz.valueChanged.connect(self.worker.set_dz)
        self.horizontalSlider_rx.valueChanged.connect(self.worker.set_rx)
        self.horizontalSlider_ry.valueChanged.connect(self.worker.set_ry)
        self.horizontalSlider_rz.valueChanged.connect(self.worker.set_rz)
        self.worker.start()
        
        v = [-20, -70]
        self.publisherNode.leg_servo_joint_cmd([18, 19], 
                                               [v[0], v[1]], 
                                               [200]*2, True)
        self.horizontalSlider_leg_18.setValue(v[0])
        self.horizontalSlider_leg_19.setValue(v[1])

        self.checkBox_physical.setChecked(True)

    def rod_climb(self, str):
        if str == "front_open":
            self.on_horizontalSlider_claw_front_valueChanged(20000)
        elif str == "front_close":
            self.on_horizontalSlider_claw_front_valueChanged(-20000)
        elif str == "back_open":
            self.on_horizontalSlider_claw_back_valueChanged(20000)
        elif str == "back_close":
            self.on_horizontalSlider_claw_back_valueChanged(-20000)
        elif str == "release":
            self.on_pushButton_claw_motor_release_clicked()
        elif str == "long":
            self.on_horizontalSlider_leg_01_rod_climb_valueChanged(-30)
        elif str == "short":
            self.on_horizontalSlider_leg_01_rod_climb_valueChanged(-60)

    def control_leg_local_motion(self, value):
    
        v = value

        self.publisherNode.leg_servo_joint_cmd([1,2,3,             5,6,7,           9,10,11,          13,14,15,           17,18,19,           21,22,23], 
                                               [v[0],v[1],v[2],  v[4],v[5],v[6],  v[8],v[9],v[10],  v[12],v[13],v[14],  v[16],v[17],v[18],  v[20],v[21],v[22]], 
                                               [500]*18, True)

    def control_leg_manipulation(self, value):

        v = value
        self.publisherNode.leg_servo_joint_cmd([1,             5,6,7,           9,10,11,          13,14,15,           17,18,19,           21], 
                                               [v[0],          v[4],v[5],v[6],  v[8],v[9],v[10],  v[12],v[13],v[14],  v[16],v[17],v[18],  v[20]], 
                                               [50]*18, True)
        
    def control_stick(self, value):
        v = value

        self.publisherNode.leg_servo_joint_cmd([1,2,3,             5,6,7,           9,10,11,          13,14,15,           17,          21,22,23], 
                                               [v[0],v[1],v[2],  v[4],v[5],v[6],  v[8],v[9],v[10],  v[12],v[13],v[14],  v[16],      v[20],v[21],v[22]], 
                                               [500]*18, True)
        
        # self.doubleSpinBox_leg_01.setValue(value[0])
        # self.doubleSpinBox_leg_02.setValue(value[1])
        # self.doubleSpinBox_leg_03.setValue(value[2])
        # self.doubleSpinBox_leg_04.setValue(value[3])
        # self.doubleSpinBox_leg_05.setValue(value[4])
        # self.doubleSpinBox_leg_06.setValue(value[5])
        # self.doubleSpinBox_leg_07.setValue(value[6])
        # self.doubleSpinBox_leg_08.setValue(value[7])
        # self.doubleSpinBox_leg_09.setValue(value[8])
        # self.doubleSpinBox_leg_10.setValue(value[9])
        # self.doubleSpinBox_leg_11.setValue(value[10])
        # self.doubleSpinBox_leg_12.setValue(value[11])
        # self.doubleSpinBox_leg_13.setValue(value[12])
        # self.doubleSpinBox_leg_14.setValue(value[13])
        # self.doubleSpinBox_leg_15.setValue(value[14])
        # self.doubleSpinBox_leg_16.setValue(value[15])
        # self.doubleSpinBox_leg_17.setValue(value[16])
        # self.doubleSpinBox_leg_18.setValue(value[17])
        # self.doubleSpinBox_leg_19.setValue(value[18])
        # self.doubleSpinBox_leg_20.setValue(value[19])
        # self.doubleSpinBox_leg_21.setValue(value[20])
        # self.doubleSpinBox_leg_22.setValue(value[21])
        # self.doubleSpinBox_leg_23.setValue(value[22])
        # self.doubleSpinBox_leg_24.setValue(value[23])

    # 上电控制
    def on_pushButton_power_control_clicked(self):
        self.publisherNode.powerOn([self.checkBox_foot_lf.isChecked(), self.checkBox_foot_lm.isChecked(), self.checkBox_foot_lb.isChecked(), 
                                    self.checkBox_foot_rf.isChecked(), self.checkBox_foot_rm.isChecked(), self.checkBox_foot_rb.isChecked(),
                                    self.checkBox_leg_lf.isChecked(), self.checkBox_leg_lm.isChecked(), self.checkBox_leg_lb.isChecked(), 
                                    self.checkBox_leg_rf.isChecked(), self.checkBox_leg_rm.isChecked(), self.checkBox_leg_rb.isChecked()])

    # 腿部上电
    def on_pushButton_power_on_leg_clicked(self):
        
        self.checkBox_leg_lf.setChecked(True)
        self.checkBox_leg_lm.setChecked(True)
        self.checkBox_leg_lb.setChecked(True)
        self.checkBox_leg_rf.setChecked(True)
        self.checkBox_leg_rm.setChecked(True)
        self.checkBox_leg_rb.setChecked(True)

        self.publisherNode.powerOn([self.checkBox_foot_lf.isChecked(), self.checkBox_foot_lm.isChecked(), self.checkBox_foot_lb.isChecked(), 
                                    self.checkBox_foot_rf.isChecked(), self.checkBox_foot_rm.isChecked(), self.checkBox_foot_rb.isChecked(),
                                    self.checkBox_leg_lf.isChecked(), self.checkBox_leg_lm.isChecked(), self.checkBox_leg_lb.isChecked(), 
                                    self.checkBox_leg_rf.isChecked(), self.checkBox_leg_rm.isChecked(), self.checkBox_leg_rb.isChecked()])
    
    # 末端上电
    def on_pushButton_power_on_end_effector_clicked(self):

        self.checkBox_foot_lf.setChecked(True)
        self.checkBox_foot_lm.setChecked(True)
        self.checkBox_foot_lb.setChecked(True)
        self.checkBox_foot_rf.setChecked(True)
        self.checkBox_foot_rm.setChecked(True)
        self.checkBox_foot_rb.setChecked(True)

        self.publisherNode.powerOn([self.checkBox_foot_lf.isChecked(), self.checkBox_foot_lm.isChecked(), self.checkBox_foot_lb.isChecked(), 
                                    self.checkBox_foot_rf.isChecked(), self.checkBox_foot_rm.isChecked(), self.checkBox_foot_rb.isChecked(),
                                    self.checkBox_leg_lf.isChecked(), self.checkBox_leg_lm.isChecked(), self.checkBox_leg_lb.isChecked(), 
                                    self.checkBox_leg_rf.isChecked(), self.checkBox_leg_rm.isChecked(), self.checkBox_leg_rb.isChecked()])

    # 断电控制
    def on_pushButton_power_off_clicked(self):
        
        self.checkBox_foot_lf.setChecked(False)
        self.checkBox_foot_lm.setChecked(False)
        self.checkBox_foot_lb.setChecked(False)
        self.checkBox_foot_rf.setChecked(False)
        self.checkBox_foot_rm.setChecked(False)
        self.checkBox_foot_rb.setChecked(False)

        self.checkBox_leg_lf.setChecked(False)
        self.checkBox_leg_lm.setChecked(False)
        self.checkBox_leg_lb.setChecked(False)
        self.checkBox_leg_rf.setChecked(False)
        self.checkBox_leg_rm.setChecked(False)
        self.checkBox_leg_rb.setChecked(False)

        self.publisherNode.powerOn([self.checkBox_foot_lf.isChecked(), self.checkBox_foot_lm.isChecked(), self.checkBox_foot_lb.isChecked(), 
                                    self.checkBox_foot_rf.isChecked(), self.checkBox_foot_rm.isChecked(), self.checkBox_foot_rb.isChecked(),
                                    self.checkBox_leg_lf.isChecked(), self.checkBox_leg_lm.isChecked(), self.checkBox_leg_lb.isChecked(), 
                                    self.checkBox_leg_rf.isChecked(), self.checkBox_leg_rm.isChecked(), self.checkBox_leg_rb.isChecked()])

    def on_horizontalSlider_leg_01_rod_climb_valueChanged(self, a1):
        a2 = -90 - a1
        c1 = 3
        self.publisherNode.leg_servo_joint_cmd([1,2,3,             5,6,7,            9,10,11,          13,14,15,           17,18,19,      21,22,23], 
                                               [-30.0, a1 + c1, a2+10,   60.0, 85.0, 85.0,   30.0, a1, a2-10,   -30.0, a1, a2-10,   -60.0, 85.0, 85.0,   30.0, a1, a2+10], 
                                               [200]*18, True)
        
    # 获取末端执行器遥测
    def on_pushButton_claw_info_clicked(self):
        id = self.spinBox_foot_id_claw_info.value()
        self.publisherNode.get_claw_info(id)
    def on_pushButton_claw_info_1_clicked(self):
        self.publisherNode.get_claw_info(1)
    def on_pushButton_claw_info_2_clicked(self):
        self.publisherNode.get_claw_info(2)
    def on_pushButton_claw_info_3_clicked(self):
        self.publisherNode.get_claw_info(3)
    def on_pushButton_claw_info_4_clicked(self):
        self.publisherNode.get_claw_info(4)
    def on_pushButton_claw_info_5_clicked(self):
        self.publisherNode.get_claw_info(5)
    def on_pushButton_claw_info_6_clicked(self):
        self.publisherNode.get_claw_info(6)

    # 获取末端执行器薄膜压力测量
    def on_pushButton_press_info_clicked(self):
        id = self.spinBox_foot_id_press_info.value()
        self.publisherNode.get_claw_press_info(id)
    def on_pushButton_press_info_1_clicked(self):
        self.publisherNode.get_claw_press_info(1)
    def on_pushButton_press_info_2_clicked(self):
        self.publisherNode.get_claw_press_info(2)
    def on_pushButton_press_info_3_clicked(self):
        self.publisherNode.get_claw_press_info(3)
    def on_pushButton_press_info_4_clicked(self):
        self.publisherNode.get_claw_press_info(4)
    def on_pushButton_press_info_5_clicked(self):
        self.publisherNode.get_claw_press_info(5)
    def on_pushButton_press_info_6_clicked(self):
        self.publisherNode.get_claw_press_info(6)

    def on_pushButton_end_effector_nian_clicked(self):
        self.horizontalSlider_pwm_1.setValue(1700 + random.randint(-10, 10))
        sleep(0.02)
        self.horizontalSlider_pwm_2.setValue(1000 + random.randint(-10, 10))
        sleep(0.02)
        self.horizontalSlider_pwm_3.setValue(1700 + random.randint(-10, 10))
        sleep(0.02)
        self.horizontalSlider_pwm_4.setValue(1000 + random.randint(-10, 10))

    def on_pushButton_end_effector_tuo_clicked(self):
        self.horizontalSlider_pwm_1.setValue(1800 + random.randint(-10, 10))
        sleep(0.02)
        self.horizontalSlider_pwm_2.setValue(2200 + random.randint(-10, 10))
        sleep(0.02)
        self.horizontalSlider_pwm_3.setValue(1800 + random.randint(-10, 10))
        sleep(0.02)
        self.horizontalSlider_pwm_4.setValue(2200 + random.randint(-10, 10))

    def on_pushButton_end_effector_huifu_clicked(self):
        self.horizontalSlider_pwm_1.setValue(1800 + random.randint(-10, 10))
        sleep(0.02)
        self.horizontalSlider_pwm_2.setValue(1000 + random.randint(-10, 10))
        sleep(0.02)
        self.horizontalSlider_pwm_3.setValue(1800 + random.randint(-10, 10))
        sleep(0.02)
        self.horizontalSlider_pwm_4.setValue(1000 + random.randint(-10, 10))

    # 左前关节
    def on_horizontalSlider_leg_01_valueChanged(self, value):
        self.publisherNode.leg_servo_joint_cmd(1, value, 500, self.checkBox_physical.isChecked())
    def on_horizontalSlider_leg_02_valueChanged(self, value):
        self.publisherNode.leg_servo_joint_cmd(2, value, 500, self.checkBox_physical.isChecked())
    def on_horizontalSlider_leg_03_valueChanged(self, value):
        self.publisherNode.leg_servo_joint_cmd(3, value, 500, self.checkBox_physical.isChecked())
    def on_horizontalSlider_leg_04_valueChanged(self, value):
        self.publisherNode.leg_end_joint_cmd(4, value, 100, self.checkBox_physical.isChecked())
    # 左中关节
    def on_horizontalSlider_leg_05_valueChanged(self, value):
        self.publisherNode.leg_servo_joint_cmd(5, value, 500, self.checkBox_physical.isChecked())
    def on_horizontalSlider_leg_06_valueChanged(self, value):
        self.publisherNode.leg_servo_joint_cmd(6, value, 500, self.checkBox_physical.isChecked())
    def on_horizontalSlider_leg_07_valueChanged(self, value):
        self.publisherNode.leg_servo_joint_cmd(7, value, 500, self.checkBox_physical.isChecked())
    def on_horizontalSlider_leg_08_valueChanged(self, value):
        self.publisherNode.leg_end_joint_cmd(8, value, 100, self.checkBox_physical.isChecked())
    # 左后关节
    def on_horizontalSlider_leg_09_valueChanged(self, value):
        self.publisherNode.leg_servo_joint_cmd(9, value, 500, self.checkBox_physical.isChecked())
    def on_horizontalSlider_leg_10_valueChanged(self, value):
        self.publisherNode.leg_servo_joint_cmd(10, value, 500, self.checkBox_physical.isChecked())
    def on_horizontalSlider_leg_11_valueChanged(self, value):
        self.publisherNode.leg_servo_joint_cmd(11, value, 500, self.checkBox_physical.isChecked())
    def on_horizontalSlider_leg_12_valueChanged(self, value):
        self.publisherNode.leg_end_joint_cmd(12, value, 100, self.checkBox_physical.isChecked())
    # 右后关节
    def on_horizontalSlider_leg_13_valueChanged(self, value):
        self.publisherNode.leg_servo_joint_cmd(13, value, 500, self.checkBox_physical.isChecked())
    def on_horizontalSlider_leg_14_valueChanged(self, value):
        self.publisherNode.leg_servo_joint_cmd(14, value, 500, self.checkBox_physical.isChecked())
    def on_horizontalSlider_leg_15_valueChanged(self, value):
        self.publisherNode.leg_servo_joint_cmd(15, value, 500, self.checkBox_physical.isChecked())
    def on_horizontalSlider_leg_16_valueChanged(self, value):
        self.publisherNode.leg_end_joint_cmd(16, value, 100, self.checkBox_physical.isChecked())
    # 右中关节
    def on_horizontalSlider_leg_17_valueChanged(self, value):
        self.publisherNode.leg_servo_joint_cmd(17, value, 500, self.checkBox_physical.isChecked())
    def on_horizontalSlider_leg_18_valueChanged(self, value):
        self.publisherNode.leg_servo_joint_cmd(18, value, 500, self.checkBox_physical.isChecked())
    def on_horizontalSlider_leg_19_valueChanged(self, value):
        self.publisherNode.leg_servo_joint_cmd(19, value, 500, self.checkBox_physical.isChecked())
    def on_horizontalSlider_leg_20_valueChanged(self, value):
        self.publisherNode.leg_end_joint_cmd(20, value, 100, self.checkBox_physical.isChecked())
    # 右前关节
    def on_horizontalSlider_leg_21_valueChanged(self, value):
        self.publisherNode.leg_servo_joint_cmd(21, value, 500, self.checkBox_physical.isChecked())
    def on_horizontalSlider_leg_22_valueChanged(self, value):
        self.publisherNode.leg_servo_joint_cmd(22, value, 500, self.checkBox_physical.isChecked())
    def on_horizontalSlider_leg_23_valueChanged(self, value):
        self.publisherNode.leg_servo_joint_cmd(23, value, 500, self.checkBox_physical.isChecked())
    def on_horizontalSlider_leg_24_valueChanged(self, value):
        self.publisherNode.leg_end_joint_cmd(24, value, 100, self.checkBox_physical.isChecked())
    # 同步控制
    def on_horizontalSlider_leg_all_01_valueChanged(self, value):
        self.publisherNode.leg_servo_joint_cmd([1, 5, 9, 13, 17, 21], [1.0*value]*6, [400.0]*6, self.checkBox_physical.isChecked())
    def on_horizontalSlider_leg_all_02_valueChanged(self, value):
        self.publisherNode.leg_servo_joint_cmd([2, 6, 10, 14, 18, 22], [1.0*value]*6, [400.0]*6, self.checkBox_physical.isChecked())
    def on_horizontalSlider_leg_all_03_valueChanged(self, value):
        self.publisherNode.leg_servo_joint_cmd([3, 7, 11, 15, 19, 23], [1.0*value]*6, [400.0]*6, self.checkBox_physical.isChecked())
    def on_horizontalSlider_leg_all_04_valueChanged(self, value):
        self.publisherNode.leg_end_joint_cmd(4, value, 100, self.checkBox_physical.isChecked())
        self.publisherNode.leg_end_joint_cmd(8, value, 100, self.checkBox_physical.isChecked())
        self.publisherNode.leg_end_joint_cmd(12, value, 100, self.checkBox_physical.isChecked())
        self.publisherNode.leg_end_joint_cmd(16, value, 100, self.checkBox_physical.isChecked())
        self.publisherNode.leg_end_joint_cmd(20, value, 100, self.checkBox_physical.isChecked())
        self.publisherNode.leg_end_joint_cmd(24, value, 100, self.checkBox_physical.isChecked())
        
    def on_horizontalSlider_leg_10_nianfu_valueChanged(self, value):
        self.publisherNode.leg_servo_joint_cmd(18, value, 100, True)
        self.publisherNode.leg_servo_joint_cmd(19, -90+2-value, 100, True)

    # 夹爪电机控制
    def on_horizontalSlider_claw_01_valueChanged(self, value):
        pass
        # id = self.spinBox_claw_motor_id.value()
        # if id == 1:
        #     self.publisherNode.claw_motor_cmd(1, 0, value, 5000, 0)
        #     self.publisherNode.claw_motor_cmd(6, 0, value, 5000, 0)
        # if id == 2:
        #     self.publisherNode.claw_motor_cmd(3, 0, value, 5000, 0)
        #     self.publisherNode.claw_motor_cmd(4, 0, value, 5000, 0)

    def on_horizontalSlider_claw_front_valueChanged(self, value):
        self.publisherNode.claw_motor_cmd(1, 0, value, 5000, 0)
        sleep(0.01)
        self.publisherNode.claw_motor_cmd(6, 0, value, 5000, 0)
        sleep(0.01)
        self.publisherNode.claw_motor_cmd(1, 0, value, 5000, 0)
        sleep(0.01)
        self.publisherNode.claw_motor_cmd(6, 0, value, 5000, 0)
        sleep(0.01)

    def on_horizontalSlider_claw_back_valueChanged(self, value):
        self.publisherNode.claw_motor_cmd(3, 0, value, 5000, 0)
        sleep(0.01)
        self.publisherNode.claw_motor_cmd(4, 0, value, 5000, 0)
        sleep(0.01)
        self.publisherNode.claw_motor_cmd(3, 0, value, 5000, 0)
        sleep(0.01)
        self.publisherNode.claw_motor_cmd(4, 0, value, 5000, 0)
        sleep(0.01)



    def on_pushButton_claw_motor_release_clicked(self):
        self.publisherNode.claw_motor_cmd(1, 1, 0, 2000, 0)
        self.publisherNode.claw_motor_cmd(3, 1, 0, 2000, 0)
        self.publisherNode.claw_motor_cmd(4, 1, 0, 2000, 0)
        self.publisherNode.claw_motor_cmd(6, 1, 0, 2000, 0)
        sleep(0.01)
        self.publisherNode.claw_motor_cmd(1, 1, 0, 2000, 0)
        self.publisherNode.claw_motor_cmd(3, 1, 0, 2000, 0)
        self.publisherNode.claw_motor_cmd(4, 1, 0, 2000, 0)
        self.publisherNode.claw_motor_cmd(6, 1, 0, 2000, 0)

    # 末端执行器 --> 舵机控制_1
    def on_horizontalSlider_pwm_1_valueChanged(self, value):
        claw_id = self.spinBox_foot_id.value()
        pwm_id = 0x24
        self.publisherNode.pwm_motor_cmd(claw_id, pwm_id, value)

    # 末端执行器 --> 舵机控制_2
    def on_horizontalSlider_pwm_2_valueChanged(self, value):
        claw_id = self.spinBox_foot_id.value()
        pwm_id = 0x25
        self.publisherNode.pwm_motor_cmd(claw_id, pwm_id, value)

    # 末端执行器 --> 舵机控制_3
    def on_horizontalSlider_pwm_3_valueChanged(self, value):
        claw_id = self.spinBox_foot_id.value()
        pwm_id = 0x26
        self.publisherNode.pwm_motor_cmd(claw_id, pwm_id, value)

    # 末端执行器 --> 舵机控制_4
    def on_horizontalSlider_pwm_4_valueChanged(self, value):
        claw_id = self.spinBox_foot_id.value()
        pwm_id = 0x27
        self.publisherNode.pwm_motor_cmd(claw_id, pwm_id, value)

    def slot_motor_cmd_4(self, value):
        self.publisherNode.motor_cmd_4(angle=value, speed=100)


def my_ros_spin(node):
    while rclpy.ok():
        rclpy.spin_once(node, timeout_sec=0.05)


def main(args=None):
    rclpy.init(args=args)

    minimal_publisher = MinimalPublisher()

    app = QApplication(sys.argv)
    myWin = MyWindow(minimal_publisher)
    myWin.setWindowTitle("攀爬机器人地面测试综合控制软件") 

    minimal_subscriber = MinimalSubscriber(myWin)
    
    ros_thread = threading.Thread(target=my_ros_spin, args=(minimal_subscriber,))
    ros_thread.daemon = True  # 设置为守护线程，主程序退出时自动结束
    ros_thread.start()

    myWin.show()

    sys.exit(app.exec_())

    minimal_subscriber.destroy_node()
    rclpy.shutdown()

    # Destroy the node explicitly
    # (optional - otherwise it will be done automatically
    # when the garbage collector destroys the node object)

    # minimal_subscriber.destroy_node()
    # rclpy.shutdown()


if __name__ == '__main__':
    main()
