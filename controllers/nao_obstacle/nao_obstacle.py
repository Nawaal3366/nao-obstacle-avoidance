from controller import Robot, Motion
import os

robot = Robot()
ts = int(robot.getBasicTimeStep())

gps = robot.getDevice('gps')
gps.enable(ts)

motion_path = 'E:/Documents/nao/motions'
forward    = Motion(os.path.join(motion_path, 'Forwards.motion'))
turn_right = Motion(os.path.join(motion_path, 'TurnRight60.motion'))
turn_left  = Motion(os.path.join(motion_path, 'TurnLeft60.motion'))

forward.setLoop(True)
forward.play()
print("Started!")

state = 'walk'
count = 0
avoided = []

while robot.step(ts) != -1:
    y = gps.getValues()[1]
    print(f"Y={y:.2f} State={state}")
    if state == 'walk':
        for obs in [2.0, 3.0, 4.0]:
            if obs not in avoided and abs(y - obs) < 0.6:
                avoided.append(obs)
                forward.stop()
                if len(avoided) % 2 == 1:
                    turn_right.play()
                else:
                    turn_left.play()
                state = 'avoid'
                count = 0
    elif state == 'avoid':
        count += 1
        if count >= 100:
            state = 'walk'
            count = 0
            forward.setLoop(True)
            forward.play()
            print("Resuming!")