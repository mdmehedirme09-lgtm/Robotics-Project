"""my_controller_wall_follower controller."""

from controller import Robot


def run_robot(robot):
    # Get the time step of the current world
    timestep = int(robot.getBasicTimeStep())
    max_speed = 6.28

    # Enable motors with correct e-puck device names
    left_motor = robot.getDevice('left wheel motor')
    right_motor = robot.getDevice('right wheel motor')

    left_motor.setPosition(float('inf'))
    left_motor.setVelocity(0.0)

    right_motor.setPosition(float('inf'))
    right_motor.setVelocity(0.0)

    # Enable proximity sensors
    prox_sensors = []
    for ind in range(8):
        sensor_name = 'ps' + str(ind)
        sensor = robot.getDevice(sensor_name)
        sensor.enable(timestep)
        prox_sensors.append(sensor)

    # Main loop
    while robot.step(timestep) != -1:
        # Read distance sensor values
        left_wall = prox_sensors[5].getValue() > 80.0
        left_corner = prox_sensors[6].getValue() > 80.0
        front_wall = prox_sensors[7].getValue() > 80.0

        # Determine wheel speeds based on walls
        if front_wall:
            print("Front wall detected: Turning right in place")
            left_speed = max_speed
            right_speed = -max_speed
        elif left_corner:
            print("Came too close on corner: Steer right")
            left_speed = max_speed
            right_speed = max_speed / 4
        elif left_wall:
            print("Left wall detected: Driving forward")
            left_speed = max_speed
            right_speed = max_speed
        else:
            print("No left wall: Turning left to find wall")
            left_speed = max_speed / 8
            right_speed = max_speed

        # Apply speeds to motors
        left_motor.setVelocity(left_speed)
        right_motor.setVelocity(right_speed)


if __name__ == "__main__":
    my_robot = Robot()
    run_robot(my_robot)