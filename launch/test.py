from rclpy import init, spin, shutdown
from rclpy.node import Node
from nav_msgs.msg import Odometry

init()

x_old = 0.7501
y_old = 1.6188

ow_old = 0.9934

mx = 0
my = 0
mw = 0

i=0

def callback(msg: Odometry):
    global x_old, y_old, ow_old, mx, my, mw, i

    i+=1

    X = msg.pose.pose.position.x
    Y = msg.pose.pose.position.y
    W = msg.pose.pose.orientation.w

    if i == 1:
        mx = 0
        my = 0
        mw = 0

    #print(f'd_X: {(X-x_old):.4f}')
    #print(f'd_Y: {(Y-y_old):.4f}')
    #print(f'd_W: {(W-ow_old):.4f}')

    if abs(X-x_old) > mx:
        mx = abs(X-x_old)
        #print(f'Max X: {(mx):.4f}')
    if abs(Y-y_old) > my:
        my = abs(Y-y_old)
        #print(f'Max Y: {(my):.4f}')
    if abs(W-ow_old) > mw:
        mw = abs(W-ow_old)
        #print(f'Max W: {(mw):.4f}')

    if i == 20:
        i=0
        print(f'X: {X:.4f}, Y: {Y:.4f}, W: {W:.4f}')
        print(f'mx: {mx:.4f}, my: {my:.4f}, mw: {mw:.4f}')
    x_old = X
    y_old = Y
    ow_old = W


n = Node(
    'Dnode',
    start_parameter_services=False)
subscriber = n.create_subscription(
    Odometry,
    '/odom',
    callback,
    1
)

spin(n)
shutdown()

