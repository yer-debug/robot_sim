# robot.py

# Initial robot position
robot_x = 0
robot_y = 0

# Grid size (should match grid.py)
GRID_SIZE = 5

def get_position():
    return robot_x, robot_y

def move_up():
    global robot_y
    if robot_y > 0:
        robot_y -= 1

def move_down():
    global robot_y
    if robot_y < GRID_SIZE - 1:
        robot_y += 1

def move_left():
    global robot_x
    if robot_x > 0:
        robot_x -= 1

def move_right():
    global robot_x
    if robot_x < GRID_SIZE - 1:
        robot_x += 1
