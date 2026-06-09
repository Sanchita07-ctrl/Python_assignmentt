angles = [30, -15, 45, 200, 60, 90]

# Function to check valid angles
def valid_angle(angle):
    return 0 <= angle <= 180

# Filter valid angles
valid_angles = list(filter(valid_angle, angles))

# Function to convert into servo commands
def servo_command(angle):
    return angle * 10

# Convert using map()
commands = list(map(servo_command, valid_angles))

print("Valid Angles:", valid_angles)
print("Servo Commands:", commands)