#!/usr/bin/env python3
import os
import subprocess
from datetime import datetime

import rclpy
from rclpy.node import Node
from std_msgs.msg import Bool


class StopAndMark(Node):
    def __init__(self):
        super().__init__('stop_and_mark')

        self.declare_parameter('output_file', os.path.expanduser('~/maps/stop_and_mark.txt'))
        self.declare_parameter('save_map', False)
        self.declare_parameter('map_base', os.path.expanduser('~/maps/auto_map'))
        self.declare_parameter('delay_sec', 0.0)  # можно поставить задержку

        self.output_file = str(self.get_parameter('output_file').value)
        self.save_map = bool(self.get_parameter('save_map').value)
        self.map_base = str(self.get_parameter('map_base').value)
        self.delay_sec = float(self.get_parameter('delay_sec').value)

        self.pub = self.create_publisher(Bool, '/auto_mapping/stop', 10)

        # если delay_sec=0 — стоп сразу, иначе через таймер
        if self.delay_sec <= 0.0:
            self.do_stop()
        else:
            self.create_timer(self.delay_sec, self.do_stop)

    def do_stop(self):
        # 1) посылаем STOP в топик
        msg = Bool()
        msg.data = True
        for _ in range(5):
            self.pub.publish(msg)

        # 2) создаём файл-метку
        os.makedirs(os.path.dirname(self.output_file), exist_ok=True)
        lines = [
            f"STOP SENT: {datetime.now().isoformat(timespec='seconds')}",
            "TOPIC: /auto_mapping/stop",
            f"SAVE_MAP: {self.save_map}",
        ]

        # 3) опционально сохраняем карту
        if self.save_map:
            cmd = ['ros2', 'run', 'nav2_map_server', 'map_saver_cli', '-f', self.map_base]
            try:
                res = subprocess.run(cmd, capture_output=True, text=True)
                lines.append(f"MAP_CMD: {' '.join(cmd)}")
                lines.append(f"MAP_RETURN: {res.returncode}")
                if res.stdout:
                    lines.append("MAP_STDOUT:")
                    lines.append(res.stdout.strip())
                if res.stderr:
                    lines.append("MAP_STDERR:")
                    lines.append(res.stderr.strip())
            except Exception as e:
                lines.append(f"MAP_EXCEPTION: {repr(e)}")

        with open(self.output_file, 'w', encoding='utf-8') as f:
            f.write("\n".join(lines) + "\n")

        self.get_logger().info(f"Stop sent. File created: {self.output_file}")
        rclpy.shutdown()


def main():
    rclpy.init()
    rclpy.spin(StopAndMark())


if __name__ == '__main__':
    main()

