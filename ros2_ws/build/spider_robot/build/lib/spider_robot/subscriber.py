import threading

import rclpy
from rclpy.node import Node

from std_msgs.msg import String
from std_msgs.msg import ByteMultiArray, Int16, Float32MultiArray
from motor_interfaces.msg import MotorPowerCmd, MotorCmd, MiniMotorCmd, PwmMotorCmd

import sys
from PyQt5.QtWidgets import QMainWindow, QApplication, QLabel, QTableWidgetItem
from PyQt5.QtCore import pyqtSignal, QObject, Qt
from Ui_spider import Ui_MainWindow
from time import sleep

class MinimalPublisher(Node):
    
    def __init__(self):
        super().__init__('main_interface_pub')
        self.publisher_powerCmd = self.create_publisher(MotorPowerCmd, 'power_command', 10) # 控制电源开关
        self.publisher_motorCmd = self.create_publisher(MotorCmd, 'leg_servo_joint_cmd', 10) # 控制腿部关节角度（前三个关节，舵机）
        self.publisher_minimotorCmd = self.create_publisher(MiniMotorCmd, 'leg_end_joint_cmd', 10)  # 控制腿部关节角度（第四个关节）
        self.publisher_claw_info_r = self.create_publisher(Int16, 'claw_info_id_r', 10)
        self.publisher_claw_press_info_r = self.create_publisher(Int16, 'claw_press_id_r', 10)
        self.publisher_claw_pwm_r = self.create_publisher(PwmMotorCmd, 'claw_minimotor_cmd_r', 10) # 控制末端执行器舵机

    def get_claw_info_r(self, id):
        msg = Int16()
        msg.data = id
        self.publisher_claw_info_r.publish(msg)
    
    def get_claw_press_info_r(self, id):
        msg = Int16()
        msg.data = id
        self.publisher_claw_press_info_r.publish(msg)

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

    # [下位机控制板]腿部和末端执行器断点控制
    def powerOff(self):
        msg = MotorPowerCmd()
        msg.close_cmd_1 = 0
        msg.close_cmd_2 = 0
        msg.close_cmd_3 = 0
        msg.close_cmd_4 = 0
        msg.close_cmd_5 = 0
        msg.close_cmd_6 = 0
        msg.close_cmd_7 = 0
        msg.close_cmd_8 = 0
        msg.close_cmd_9 = 0
        msg.close_cmd_10 = 0
        msg.close_cmd_11 = 0
        msg.close_cmd_12 = 0
        self.publisher_powerCmd.publish(msg)

    def motor_cmd_1(self, value):
        msg = MotorCmd()
        msg.id_list = [1, 5, 9, 13, 17, 21]
        msg.angle_list = [4096.0/360.0*(value+180.0)]*6
        msg.speed_list = [200.0]*6
        self.publisher_motorCmd.publish(msg)

    def motor_cmd_2(self, value):
        msg = MotorCmd()
        msg.id_list = [2, 6, 10, 14, 18, 22]
        msg.angle_list = [4096.0/360.0*(value+180.0)]*6
        msg.speed_list = [200.0]*6
        self.publisher_motorCmd.publish(msg)

    def motor_cmd_3(self, value):
        msg = MotorCmd()
        msg.id_list = [3, 7, 11, 15, 19, 23]
        msg.angle_list = [4096.0/360.0*(value+180.0)]*6
        msg.speed_list = [200.0]*6
        self.publisher_motorCmd.publish(msg)

    def motor_cmd_4(self, angle, speed):

        for id in [4, 8, 12, 16, 20, 24]:
            msg = MiniMotorCmd()
            msg.mode = 0
            msg.id = id
            msg.angle = angle*100
            msg.speed = speed*100
            self.publisher_minimotorCmd.publish(msg)
            sleep(0.01)

    def pwm_motor_cmd(self, claw_id, pwm_id, value):
        msg = PwmMotorCmd()
        msg.id = claw_id
        msg.motion = pwm_id
        msg.pwm = value
        self.publisher_claw_pwm_r.publish(msg)


class MinimalSubscriber(Node):
    
    def __init__(self, window):
        super().__init__('main_interface_sub')
        
        self.window = window

        self.subscription = self.create_subscription(ByteMultiArray, 'slave_ttc_data', self.listener_callback, 10)
        self.sub_claw_info_r = self.create_subscription(Float32MultiArray, 'claw_ttc_data', self.callback_claw_info_r, 10)
        self.sub_claw_press_r = self.create_subscription(Float32MultiArray, 'claw_press_r', self.callback_claw_press_info_r, 10)

        self.subscription  # prevent unused variable warning

    def callback_claw_info_r(self, msg):
        self.get_logger().info('I heard: "%s"' % msg.data)
        self.window.tableWidget_ttc_foot.setItem(0, 3, QTableWidgetItem(f"{msg.data[0]:.0f}"))
        self.window.tableWidget_ttc_foot.setItem(1, 3, QTableWidgetItem(f"{msg.data[1]:.2f}"))
        self.window.tableWidget_ttc_foot.setItem(2, 3, QTableWidgetItem(f"{msg.data[2]:.2f}"))
        self.window.tableWidget_ttc_foot.setItem(3, 3, QTableWidgetItem(f"{msg.data[3]:.2f}"))
        self.window.tableWidget_ttc_foot.setItem(4, 3, QTableWidgetItem(f"{msg.data[4]:.2f}"))
        self.window.tableWidget_ttc_foot.setItem(5, 3, QTableWidgetItem(f"{msg.data[5]:.2f}"))
        self.window.tableWidget_ttc_foot.setItem(6, 3, QTableWidgetItem(f"{msg.data[6]:.2f}"))

    def callback_claw_press_info_r(self, msg):
        self.get_logger().info('I heard: "%s"' % msg.data)
        self.window.tableWidget_press_foot.setItem(0, 3, QTableWidgetItem(f"{msg.data[0]:.0f}"))
        self.window.tableWidget_press_foot.setItem(1, 3, QTableWidgetItem(f"{msg.data[1]:.2f}"))
        self.window.tableWidget_press_foot.setItem(2, 3, QTableWidgetItem(f"{msg.data[2]:.2f}"))
        self.window.tableWidget_press_foot.setItem(3, 3, QTableWidgetItem(f"{msg.data[3]:.2f}"))
        self.window.tableWidget_press_foot.setItem(4, 3, QTableWidgetItem(f"{msg.data[4]:.2f}"))
        self.window.tableWidget_press_foot.setItem(5, 3, QTableWidgetItem(f"{msg.data[5]:.2f}"))
        self.window.tableWidget_press_foot.setItem(6, 3, QTableWidgetItem(f"{msg.data[6]:.2f}"))

    def listener_callback(self, msg):
        # self.get_logger().info('I heard: "%s"' % msg.data)

        for row in range(26):
            start = 2 * row + 5
            end = start + 2
            bytes_slice = msg.data[start:end]
            reversed_bytes = bytes_slice[::-1]
            value = int.from_bytes(b''.join(reversed_bytes), byteorder='little', signed=False)*0.001

            # print(value)
            self.window.signal_update_value.emit(value, row)


class MyWindow(QMainWindow, Ui_MainWindow):
    
    signal_clicked = pyqtSignal()
    signal_update_value = pyqtSignal(float, int)

    signal_minimotorCmd = pyqtSignal(int)

    def __init__(self, publisher_node):
        super(MyWindow,self).__init__()
        self.setupUi(self)

        self.tableWidget_ttc_mainboard.setColumnCount(3);
        self.tableWidget_ttc_mainboard.setRowCount(13);
        self.tableWidget_ttc_mainboard.setHorizontalHeaderLabels(["类别", "电压（V）", "电流（A）"]) # 设置表头

        # name = [["关节电压-左前", "V"], ["关节电压-左中", "V"], ["关节电压-左后", "V"], ["关节电压-右前", "V"], ["关节电压-右中", "V"], ["关节电压-右后", "V"],
        #         ["执行器电压-左前", "V"], ["执行器电压-左中", "V"], ["执行器电压-左后", "V"], ["执行器电压-右前", "V"], ["执行器电压-右中", "V"], ["执行器电压-右后", "V"],
        #         ["电压-主控制板", "V"],
        #         ["关节电流-左前", "A"], ["关节电流-左中", "A"], ["关节电流-左后", "A"], ["关节电流-右前", "A"], ["关节电流-右中", "A"], ["关节电流-右后", "A"],
        #         ["执行器电流-左前", "A"], ["执行器电流-左中", "A"], ["执行器电流-左后", "A"], ["执行器电流-右前", "A"], ["执行器电流-右中", "A"], ["执行器电流-右后", "A"],
        #         ["电流-主控制板", "A"]];

        name = ["左前-执行器", "左中-执行器", "左后-执行器", "右前-执行器", "右中-执行器", "右后-执行器",
                "左前-关节", "左中-关节", "左后-关节", "右前-关节", "右中-关节", "右后-关节",
                "主控制板"];
        
        for row in range(13):
            self.tableWidget_ttc_mainboard.setItem(row, 0, QTableWidgetItem(name[row]));
            
        self.tableWidget_ttc_foot.setColumnCount(6);
        self.tableWidget_ttc_foot.setRowCount(7);
        self.tableWidget_ttc_foot.setVerticalHeaderLabels(["id", "舵机电流（A）", "夹爪电机电流（A）", "舵机电压（V）", "夹爪电机电压（V）", "内部温度（度）", "外部温度（度）"]) # 设置表头
        self.tableWidget_ttc_foot.setItem(0, 0, QTableWidgetItem('左前'));
        self.tableWidget_ttc_foot.setItem(0, 1, QTableWidgetItem('左中'));
        self.tableWidget_ttc_foot.setItem(0, 2, QTableWidgetItem('左后'));
        self.tableWidget_ttc_foot.setItem(0, 3, QTableWidgetItem('右前'));
        self.tableWidget_ttc_foot.setItem(0, 4, QTableWidgetItem('右中'));
        self.tableWidget_ttc_foot.setItem(0, 5, QTableWidgetItem('右后'));

        self.tableWidget_press_foot.setColumnCount(6);
        self.tableWidget_press_foot.setRowCount(7);
        self.tableWidget_press_foot.setVerticalHeaderLabels(["id", "press_1", "press_2", "press_3", "press_4", "press_5", "press_6"]) # 设置表头
        self.tableWidget_press_foot.setItem(0, 0, QTableWidgetItem('左前'));
        self.tableWidget_press_foot.setItem(0, 1, QTableWidgetItem('左中'));
        self.tableWidget_press_foot.setItem(0, 2, QTableWidgetItem('左后'));
        self.tableWidget_press_foot.setItem(0, 3, QTableWidgetItem('右前'));
        self.tableWidget_press_foot.setItem(0, 4, QTableWidgetItem('右中'));
        self.tableWidget_press_foot.setItem(0, 5, QTableWidgetItem('右后'));

        ######
        self.value_labels = []
        for row in range(26):
            label = QLabel(f"Row {row}: 0.000", self)
            label.setAlignment(Qt.AlignCenter)
            self.value_labels.append(label)
            # 假设你的UI有一个垂直布局来放置这些标签
            self.verticalLayout.addWidget(label)  # 根据实际布局调整
        
        self.signal_update_value.connect(self.update_value_display)
        self.signal_minimotorCmd.connect(self.slot_motor_cmd_4)

        self.publisherNode = publisher_node


    def update_value_display(self, value, row):
        if 0 <= row < len(self.value_labels):
            if row < 13:
                self.tableWidget_ttc_mainboard.setItem(row, 1, QTableWidgetItem(f"{value:.2f}"));
            else:
                self.tableWidget_ttc_mainboard.setItem(row-13, 2, QTableWidgetItem(f"{value:.2f}"));


    def on_pushButton_clicked(self):
        self.publisherNode.powerOn([self.checkBox_foot_lf.isChecked(), self.checkBox_foot_lm.isChecked(), self.checkBox_foot_lb.isChecked(), 
                                    self.checkBox_foot_rf.isChecked(), self.checkBox_foot_rm.isChecked(), self.checkBox_foot_rb.isChecked(),
                                    self.checkBox_leg_lf.isChecked(), self.checkBox_leg_lm.isChecked(), self.checkBox_leg_lb.isChecked(), 
                                    self.checkBox_leg_rf.isChecked(), self.checkBox_leg_rm.isChecked(), self.checkBox_leg_rb.isChecked()])

    def on_pushButton_2_clicked(self):
        self.publisherNode.powerOff()

    def on_pushButton_claw_info_clicked(self):
        id = self.spinBox_foot_id.value()
        self.publisherNode.get_claw_info_r(id)

    def on_pushButton_claw_press_info_clicked(self):
        id = self.spinBox_foot_id.value()
        self.publisherNode.get_claw_press_info_r(id)

    def slot_clicked(self):
        pass    

    def on_horizontalSlider_01_valueChanged(self, value):
        self.publisherNode.motor_cmd_1(value)

    def on_horizontalSlider_02_valueChanged(self, value):
        self.publisherNode.motor_cmd_2(value)

    def on_horizontalSlider_03_valueChanged(self, value):
        self.publisherNode.motor_cmd_3(value)

    def on_horizontalSlider_04_valueChanged(self, value):
        self.signal_minimotorCmd.emit(value)
    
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
        # print(1)


def main(args=None):
    rclpy.init(args=args)

    minimal_publisher = MinimalPublisher()

    app = QApplication(sys.argv)
    myWin = MyWindow(minimal_publisher)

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
