# STEP 1: Configure RCLPY and BASIC Libraries
from rclpy import init, spin, shutdown
from rclpy.node import Node
from geometry_msgs.msg import Twist
from std_msgs.msg import Bool
from std_msgs.msg import String

from sys import stdout
from numpy import frombuffer

# STEP 2: Configure ROS, MSG and Flush
init()
stdout.reconfigure(write_through=True)
msg = String()
I = True #False
is_available = False

i = 0
d = None

# STEP 3: Define Subscriber Callback and Set MSG
def callback(incoming):
    global I, is_available, d

    # STEP 3.1: Check For Raw Bytes -> Main Conditions
    if isinstance(incoming, bytes):
        vel = frombuffer(incoming,dtype='<f8',count=6,offset=4)

        if vel[5] >= 0.01:
            d = "LEFT"
            msg.data = "LEFT"
            I = True
        elif vel[5] <= -0.01:
            d = "RIGHT"
            msg.data = "RIGHT"
            I = True
        elif vel[0] >= 0.05:
            d = "FORWARD"
            msg.data = "FORWARD"
            I = True
        else:
            I = False

    # STEP 3.2: Check For Bool -> Availability
    if isinstance(incoming, Bool):
        is_available = incoming.data
        print(is_available, flush = True)

# STEP 4: Define Publisher Callback
def publisher_callback():
    global i, is_available, msg, d

    if not is_available:
        msg.data = "STATUS"
        d="STATUS"
        publisher.publish(msg)
        print("Status? ", flush = True)

    # STEP 4.1: Publish Only When Data Arrives and Is Available
    if I and is_available:
        publisher.publish(msg)
        i += 1
        print(d+":"+str(i), flush = True)
        is_available = False

# STEP 5: Define Node, Subscriber and Publisher
n = Node(
    'Vel2TxT_node',
    enable_rosout=False,
    start_parameter_services=False)
subscriber = n.create_subscription(
    Twist,
    '/cmd_vel',
    callback,
    1,
    raw=True
)
Availability_subscriber = n.create_subscription(
    Bool,
    '/esp32/availability',
    callback,
    1
)
publisher = n.create_publisher(
    String,
    '/cmd_str',
    1
)
n.create_timer(0.1, publisher_callback)

# STEP 6: Spin Node and Shutdown RCLPY
spin(n)
shutdown()

