#!/usr/bin/env python3
import rclpy
from rclpy.serialization import deserialize_message  # 新增反序列化模块
from sensor_msgs.msg import Image  # 导入消息类型
from rosbag2_py import SequentialReader, StorageOptions, ConverterOptions
import subprocess

def save_images_to_mp4_ffmpeg():
    # ===== 配置参数 =====
    bag_path = "/home/kevin/video_bag_mono"
    topic_name = "/camera_mono_0/image_raw"
    output_file = "output.mp4"
    fps = 30
    encoding = "bgr8"  # 根据实际消息调整：bgr8/rgb8
    # ===================

    rclpy.init()
    
    # 配置Bag读取器
    storage_options = StorageOptions(uri=bag_path, storage_id="sqlite3")
    converter_options = ConverterOptions("cdr", "cdr")
    reader = SequentialReader()
    reader.open(storage_options, converter_options)

    # 动态获取分辨率（先读取一帧）
    width, height = None, None
    first_frame_data = None
    while reader.has_next() and not width:
        topic, data, _ = reader.read_next()
        if topic == topic_name:
            msg = deserialize_message(data, Image)  # 反序列化
            width, height = msg.width, msg.height
            first_frame_data = msg.data  # 保存第一帧数据
            print(f"▶ 获取分辨率: {width}x{height}")

    if not width:
        print("❌ 未找到图像消息！")
        rclpy.shutdown()
        return

    # 启动FFmpeg进程（使用动态分辨率）
    ffmpeg_cmd = [
        "ffmpeg",
        "-y",
        "-f", "rawvideo",
        "-pixel_format", "bgr24" if "bgr" in encoding else "rgb24",
        "-video_size", f"{width}x{height}",  # 动态设置
        "-framerate", str(fps),
        "-i", "pipe:0",
        "-c:v", "libx264",
        "-preset", "fast",
        "-crf", "22",
        output_file
    ]
    ffmpeg = subprocess.Popen(ffmpeg_cmd, stdin=subprocess.PIPE)

    try:
        # 写入第一帧
        if first_frame_data:
            ffmpeg.stdin.write(first_frame_data.tobytes())
        
        # 继续处理剩余帧
        count = 1
        while reader.has_next():
            topic, data, _ = reader.read_next()
            if topic == topic_name:
                msg = deserialize_message(data, Image)  # 反序列化
                ffmpeg.stdin.write(msg.data.tobytes())  # 直接写入图像数据
                count += 1
                if count % 30 == 0:
                    print(f"已处理 {count} 帧...")
        
        print(f"✅ 转换完成! 共处理 {count} 帧，保存至: {output_file}")

    except Exception as e:
        print(f"❌ 错误: {str(e)}")
    finally:
        ffmpeg.stdin.close()
        ffmpeg.wait()
        rclpy.shutdown()

if __name__ == '__main__':
    save_images_to_mp4_ffmpeg()
    