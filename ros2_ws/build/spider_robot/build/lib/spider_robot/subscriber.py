import threading

import rclpy
from rclpy.node import Node

from std_msgs.msg import String
from std_msgs.msg import ByteMultiArray


import sys
from PyQt5.QtWidgets import QMainWindow,QApplication,QLabel
from PyQt5.QtCore import pyqtSignal, QObject, Qt
from Ui_spider import Ui_MainWindow


class MyWindow(QMainWindow,Ui_MainWindow):
    
    signal_clicked = pyqtSignal()

    signal_update_value = pyqtSignal(float, int)

    def __init__(self,parent =None):
        super(MyWindow,self).__init__(parent)
        self.setupUi(self)
        
        ######
        self.value_labels = []
        for row in range(26):
            label = QLabel(f"Row {row}: 0.000", self)
            label.setAlignment(Qt.AlignCenter)
            self.value_labels.append(label)
            # 假设你的UI有一个垂直布局来放置这些标签
            self.verticalLayout.addWidget(label)  # 根据实际布局调整
        
        self.signal_update_value.connect(self.update_value_display)
        ########


    def update_value_display(self, value, row):
        if 0 <= row < len(self.value_labels):
            self.value_labels[row].setText(f"Row {row}: {value:.3f}")
    

    def on_pushButton_clicked(self):
        self.signal_clicked.emit()

    def slot_clicked(self):
        pass
    
    def slot_clicked_2(self):
        pass


class MinimalSubscriber(Node):

    def __init__(self, window):
        super().__init__('minimal_subscriber')
        
        self.window = window

        self.subscription = self.create_subscription(
            ByteMultiArray,
            'ttc_data',
            self.listener_callback,
            10)
        self.subscription  # prevent unused variable warning

    def listener_callback(self, msg):
        self.get_logger().info('I heard: "%s"' % msg.data)


        for row in range(26):
            start = 2 * row + 5
            end = start + 2
            bytes_slice = msg.data[start:end]
            reversed_bytes = bytes_slice[::-1]
            value = int.from_bytes(b''.join(reversed_bytes), byteorder='little', signed=False)*0.001

            # print(value)
            self.window.signal_update_value.emit(value, row)

        print(1)

def my_ros_spin(node):
    while rclpy.ok():
        rclpy.spin_once(node, timeout_sec=0.05)
        # print(1)


def main(args=None):
    rclpy.init(args=args)

    app = QApplication(sys.argv)
    myWin = MyWindow()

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
