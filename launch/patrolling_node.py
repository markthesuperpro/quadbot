from nav2_simple_commander.robot_navigator import BasicNavigator, TaskResult
from geometry_msgs.msg import PoseStamped
from rclpy import init, shutdown
from rclpy.clock import Clock
from math import sin, cos

init()

goals = [[-0.55578, 0.331145, -0.654862],
         [0.00101093, -0.287801, -2.79442],
         [-0.716995, -0.431437, 1.42214]]

goal = PoseStamped()
goal.header.frame_id = 'map'

goal.pose.position.z = 0.0
goal.pose.orientation.x = 0.0
goal.pose.orientation.y = 0.0

nav = BasicNavigator()

idx = 0
status = True

while True:
    goal.header.stamp =  Clock().now().to_msg()

    if status:
        goal.pose.position.x = goals[idx][0]
        goal.pose.position.y = goals[idx][1]
        goal.pose.orientation.w = cos(goals[idx][2]/2.0)
        goal.pose.orientation.z = sin(goals[idx][2]/2.0)
        nav.goToPose(goal)
        status = False
    else:
        if nav.isTaskComplete() == True:
            if nav.getResult() == TaskResult.SUCCEEDED:
                status = True
                idx += 1
                if idx == 3:
                    idx = 0

shutdown()