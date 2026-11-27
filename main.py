import time

speed = 0.0      # metres per second
grav = 9.8
dt = 0.0025   # each step takes this many seconds
thrust = 0
t = 0
mass = 2
# total free fall time
# 5.5 for 100m | 14.25 for 1km

height_input = input("Drop height: ")

height = float(height_input)

def free_fall_sim():
    t_s = t
    h = height
    v = speed
    while h >= 0:
        v += grav * dt
        h -= v * dt
        t_s += dt
        if h <= 0:
            break
    return t_s

t_s = free_fall_sim()
print("Simulating free fall...")
time.sleep(1)
print(f"Free fall: {t_s:.2f} seconds | Rocket descent: {(t_s + 2):.2f} seconds")
time.sleep(2)
# total free fall time for any height inputed
tfft = t_s + 5

# Calculate values for upward thrust switch
# switch-on-time = 2 * h_0 / (a * T)
sot = 2 * height / (grav * tfft)
# switch-on-point = h_0 - 0.5 * a * t^2
sop = height - 0.5 * grav * (sot)**2
# switch-on-vel = a * t
sov = grav * sot
# Total braking time 
braking_time = tfft - sot
# Net decelaration needed for stop
a_net = sov / braking_time
# thrust needed upwards
a_thrust = a_net + grav

print(f"switch-on-time: {sot:.2f} seconds")
print(f"switch-on-point: {sop:.2f} meters")
print(f"switch-on-vel: {sov:.2f} m/s")
print(f"Net decelaration needed: {a_net:.2f} m/s^2")
print(f"Upward thrust needed: {a_thrust:.2f} Newtons")
print("Land velocity threshold: 3 m/s")
time.sleep(2)
print("Prepping descent and thrusters...")
time.sleep(2)
print("Time to read... Any key to continue")
input("continue?")
print("5")
time.sleep(1)
print("4")
time.sleep(1)
print("3")
time.sleep(1)
print("2")
time.sleep(1)
print("1")
time.sleep(1)
print("Drop...")
time.sleep(0.5)

while height >= 0:
    speed += grav * dt
    height -= speed * dt
    t += dt
    if height <= sop: 
        # decrease speed by a_thrust every step of dt
        speed -= a_thrust * dt
    if sop - 1 <= height <= sop + 1:
        print("Thrusters go!")
    # if height < 90 and speed < 1:
    #     break
    if height < 0:
        break
    print(f"{t:.2f} seconds | {height:.2f} meters | {speed:.2f} m/s")
    time.sleep(dt)

if speed > 3:
    print("pOooOOoooOOooOF. RocKet bLEw uP!!!!")

if speed < 3:
    print("Landed on the ground!")