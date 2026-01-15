
#import rclpy
#from rclpy.node import Node
#from geometry_msgs.msg import Twist
#import math

#class AutoMapper(Node):
#    def __init__(self):
#        super().__init__('auto_mapper')
#        self.pub = self.create_publisher(Twist, '/cmd_vel', 10)
#        self.timer = self.create_timer(0.1, self.move)
#        self.start_time = self.get_clock().now()

#    def move(self):
 #       msg = Twist()

       # Простое движение: спираль для покрытия помещения
  #      elapsed = (self.get_clock().now() - self.start_time).nanoseconds / 1e9

   #     msg.linear.x = 0.2
    #    msg.angular.z = 0.3 / (1 + elapsed)

     #   self.pub.publish(msg)

#def main(args=None):
#    rclpy.init(args=args)
#    node = AutoMapper()
#    rclpy.spin(node)
#    node.destroy_node()
#    rclpy.shutdown()

#if __name__ == '__main__':
#    main()
#!/usr/bin/env python3
#!/usr/bin/env python3
#!/usr/bin/env python3
#!/usr/bin/env python3
#!/usr/bin/env python3

#import rclpy
#from rclpy.node import Node
#from geometry_msgs.msg import Twist
#import math

#class AutoMapper(Node):
#    def __init__(self):
#        super().__init__('auto_mapper')
#        self.pub = self.create_publisher(Twist, '/cmd_vel', 10)
#        self.timer = self.create_timer(0.1, self.move)
#        self.start_time = self.get_clock().now()

#    def move(self):
 #       msg = Twist()

        # Простое движение: спираль для покрытия помещения
  #      elapsed = (self.get_clock().now() - self.start_time).nanoseconds / 1e9

   #     msg.linear.x = 0.2
    #    msg.angular.z = 0.3 / (1 + elapsed)

     #   self.pub.publish(msg)

#def main(args=None):
#    rclpy.init(args=args)
#    node = AutoMapper()
#    rclpy.spin(node)
#    node.destroy_node()
#    rclpy.shutdown()

#if __name__ == '__main__':
#    main()
#!/usr/bin/env python3
#!/usr/bin/env python3
#!/usr/bin/env python3
#!/usr/bin/env python3
#!/usr/bin/env python3
#!/usr/bin/env python3


import rclpy
from rclpy.node import Node

from sensor_msgs.msg import LaserScan
from geometry_msgs.msg import Twist


class AutoMappingNode(Node):

    def __init__(self):
        super().__init__('auto_mapping_node')

        # Подписчик на лидар
        self.subscription = self.create_subscription(
            LaserScan,
            '/scan',
            self.scan_callback,
            10
        )

        # Публикатор скорости
        self.cmd_pub = self.create_publisher(
            Twist,
            '/cmd_vel',
            10
        )

        self.twist = Twist()
        self.safe_distance = 0.5  # минимальная безопасная дистанция (м)

        self.get_logger().info('Auto mapping node started')

    def scan_callback(self, msg: LaserScan):
        # Проверяем расстояние прямо перед роботом
        front_distance = min(msg.ranges[0:20] + msg.ranges[-20:])

        if front_distance < self.safe_distance:
            # Препятствие — поворачиваем
            self.twist.linear.x = 0.0
            self.twist.angular.z = 0.5
        else:
            # Двигаемся вперёд
            self.twist.linear.x = 0.2
            self.twist.angular.z = 0.0

        self.cmd_pub.publish(self.twist)


def main(args=None):
    rclpy.init(args=args)
    node = AutoMappingNode()
    rclpy.spin(node)

    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()





