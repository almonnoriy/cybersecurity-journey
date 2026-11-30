# Python Fundamentals: Variables and Type Conversion

# Variables
device_name = "Workstation-05"
failed_logins = 12
cpu_usage = 67.5
firewall_active = True

# Display variable values
print("Device:", device_name)
print("Failed logins:", failed_logins)
print("CPU usage:", cpu_usage)
print("Firewall active:", firewall_active)

# Check data types
print(type(device_name))
print(type(failed_logins))
print(type(cpu_usage))
print(type(firewall_active))

# Type conversion
attempts_text = "20"
attempts_number = int(attempts_text)

cpu_text = "72.5"
cpu_number = float(cpu_text)

device_number = 105
device_text = str(device_number)

# Display converted values
print(attempts_number)
print(cpu_number)
print(device_text)
