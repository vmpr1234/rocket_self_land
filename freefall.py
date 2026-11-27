import time 

height = 100000
speed = 0.0
mass = 2
grav = 9.8
dt = 0.005
thrust = 0
t = 0

while height >= 0:
    speed += grav * dt
    height -= speed * dt
    t += dt
    if height < 1:
        break
    print(f"{t:.2f} seconds | {height:.2f} meters | {speed:.2f} m/s")
    time.sleep(dt)

if speed >= 3:
    print("POof yuoU HIT ThE GRound!!!!!!!!!!!!")
if speed <= 3:
    print("Hit the ground!")