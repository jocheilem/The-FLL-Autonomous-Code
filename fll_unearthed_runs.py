from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor, ColorSensor, UltrasonicSensor, ForceSensor
from pybricks.parameters import Button, Color, Direction, Port, Side, Stop
from pybricks.robotics import DriveBase
from pybricks.tools import wait, StopWatch
# original + a bunch of help + customed by gavindjandsigmateam created in 5dec2025 + i hope we win and this wil help 
hub = PrimeHub()

motor_C = Motor(Port.C)#set motor
motor_F = Motor(Port.F, Direction.COUNTERCLOCKWISE) # idono but it set to do the other way so just counter clock wise it
#left motor
motor_E = Motor(Port.E)
#right motor
motor_A = Motor(Port.A)

drive_base = DriveBase(
    motor_F, motor_C,
    wheel_diameter=62.4,
    axle_track=126
)


drive_base.use_gyro(True)



# ----------------------------
# TURN WITH GYRO
# ----------------------------
def turn_gyro(angle, speed, brake=True):
    drive_base.settings(
        straight_speed=200,
        straight_acceleration=200,
        turn_rate=speed * 3.6,
        turn_acceleration=200
    )

    hub.imu.reset_heading(0)

    drive_base.turn(angle)

    if brake:
        drive_base.stop()


# ----------------------------
# STRAIGHT WITH GYRO
# ----------------------------
def gyro_straight(speed, distance, brake=True):  #template 
    drive_base.settings(
        straight_speed=speed * 3.6,
        straight_acceleration=1000,
        turn_rate=180,
        turn_acceleration=180
    )

    hub.imu.reset_heading(0)

    drive_base.straight(distance)

    if brake:
        drive_base.stop()

    wait(10)  

timer = StopWatch()  

# for single motor movement use "motorname.run(degree)"" its now the best but it workits just move like it should be 

CounterProject = 0

# Loop utama
while True:
    pressed = hub.buttons.pressed()

    # Jika tombol kanan ditekan
    if Button.RIGHT in pressed:
        CounterProject += 1 #variable to save the amount of clicks for right button in spike (perspective big circle button facing you ,closer to you)
        while Button.RIGHT in hub.buttons.pressed(): #so you cant hold and then number keeps adding up
            wait(10)
    elif Button.LEFT in pressed:
        if CounterProject == 1 :         #too long              #blue area left corner roof starting position: use border
            wait(500)
            gyro_straight(100, 473, brake=True)
            motor_E.run_angle(2000, 95)
            motor_A.run_angle(1000, 480)
            motor_E.run_angle(2000, -200)
            wait(500)
            gyro_straight(100, -250, brake=True)
            gyro_straight(80, 130, brake=True)
            motor_A.run_angle(1000, -500, wait=False)
            timer.reset()

            while timer.time() <= 2700:
                motor_F.run(-650)
                motor_C.run(-500)
                wait(10)

            motor_F.stop()
            motor_C.stop()

        elif CounterProject == 2 :        #too short    #move backwords or millstone  #blue area the right corner of the map. starting position is in second subsection from the ship mission
            wait(500)
            gyro_straight(100, 720, brake=True)
            motor_C.run_angle(2000, 120)
            gyro_straight(100, -10, brake=True)
            motor_C.run_angle(2000, -290)
            gyro_straight(100, 100, brake=True)
            motor_A.run_angle(500, -600)
            motor_A.run_angle(500, 550)
            gyro_straight(100, -50, brake=True)
            turn_gyro(40, 60, brake=True)
            gyro_straight(100, 250, brake=True)
            gyro_straight(100, -370, brake=True)
            motor_F.run_angle(2000, 300)
            gyro_straight(100, 500, brake=True)
            wait(500)

        elif CounterProject == 3:                   #blue area slamming attachment, from blue go to red, also hit statue, starting position: the closet u can get from the edge, place the robot t an angle to the left
            wait(500)
            for i in range(3):
                motor_A.run_angle(5500, -200)
                wait(200)
                motor_A.run_angle(5500, 200)
                wait(200)

        elif CounterProject == 4:                      #starting position: on the first section from the curve
            wait(500)
            gyro_straight(100, 970, brake=True)
            motor_A.run_angle(5500, -270)
            wait(200)
            motor_A.run_angle(5500, 250)
            gyro_straight(100, 900, brake=True)
            
        elif CounterProject == 5:            #add forward to not hit topsoil, decrease the axel    #red area grass starting postion: first section, second subsection from the edge of the map)
            wait(500)
            gyro_straight(100, -100, brake=True)
            gyro_straight(100, 700, brake=True)
            gyro_straight(100, -150, brake=True)
            gyro_straight(100, 120, brake=True)
            gyro_straight(100, -45, brake=True)
            motor_E.run_angle(400, 910)         
            gyro_straight(45, -10, brake=True)
            gyro_straight(45, -10, brake=True)
            turn_gyro(45, 60, brake=True)
            gyro_straight(50, 110, brake=True)
            turn_gyro(-97, 60, brake=True)
            gyro_straight(25, 145, brake=True)
            gyro_straight(100, -20, brake=True)
            motor_A.run_angle(200, 100)
            turn_gyro(135, 60, brake=True)
            gyro_straight(100, 75, brake=True)
            turn_gyro(90, 60, brake=True)
            gyro_straight(100, -370, brake=True)
            gyro_straight(100, 100, brake=True)
            turn_gyro(-93, 60, brake=True)
            motor_A.run_angle(200, -60)
            gyro_straight(40, 130, brake=True)
            motor_A.run_angle(200, 600)
            motor_A.run_angle(200, -70)
            gyro_straight(40, -150, brake=True)
            turn_gyro(110, 60, brake=True)
            gyro_straight(100, 750, brake=True)


        elif CounterProject == 6:                #after moving forward, turn right abit  #raise chest, clear sand and raise ship, starting position: facing the mission, at the very edge of the map and at the edge of the wall
            wait(500)
            timer.reset()

            while timer.time() <= 2000:
                motor_F.run(600)
                motor_C.run(550)
                wait(10)

            motor_F.stop()
            motor_C.stop()
            motor_C.run_angle(1000, 50)
            motor_E.run_angle(1000, 280)
            gyro_straight(50,-50, brake=True)
            gyro_straight(50,40, brake=True)
            motor_A.run_angle(1000, -4000)
            motor_E.run_angle(1000, -270)
            gyro_straight(100, -250, brake=True)
            gyro_straight(100, 100, brake=True)
            gyro_straight(100, -650, brake=True)

        elif CounterProject == 7:
            wait(500)
            gyro_straight(100, 550, brake=True)
            gyro_straight(80, -600, brake=True)
        
        # Tunggu sampai tombol dilepas agar tidak double-count
        while Button.LEFT in hub.buttons.pressed():
            wait(10)