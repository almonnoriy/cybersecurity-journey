# Python Variables and Type Conversion


## 1. Variables in Python

While learning Python, I came across variables, which are used to store information that can be accessed and used later in a program.

A variable is created by assigning a value to a name using the assignment operator (`=`).

For example:

```python
device_name = "Workstation-05"
failed_attempts = 12
cpu_usage = 67.5
```

In this example:
- `device_name` stores a text value.
- `failed_attempts` stores a whole number.
- `cpu_usage` stores a decimal number.

I also learned that Python does not require me to declare the data type before creating a variable. It determines the type from the value assigned to it.

## 2. Naming Variables

Python has some rules that should be followed when naming variables.

- A variable name must begin with a letter or an underscore.
- It cannot begin with a number.
- Spaces are not allowed in variable names.
- Variable names are case-sensitive.
- Python keywords cannot be used as variable names.

For example:

```python
user_name = "Hamdaan"
login_count = 5
account_active = True
```

I also learned about `snake_case`, which is a common naming convention in Python. It involves writing words in lowercase and separating them with underscores.

For example, `total_login_attempts` is easier to read than `totalloginattempts`.

## 3. Basic Data Types

Python has different data types for representing different kinds of information. Some of the basic types I learned are:

### Integer (int)

Integers are whole numbers without decimal points.

```python
number_of_devices = 25
failed_logins = 8
```

### Float (float)

Floats are numbers that contain decimal points.

```python
server_uptime = 99.95
download_speed = 12.75
```

### String (str)

Strings are used to represent text. They are written inside single or double quotation marks.

```python
username = "Hamdaan"
operating_system = "Windows 11"
```

### Boolean (bool)

Boolean values represent either `True` or `False`.

```python
firewall_enabled = True
account_locked = False
```

These data types are useful because programs often need to work with different kinds of information.

## 4. Checking the Type of a Variable

Another thing I learned is how to check the data type of a variable using Python's built-in `type()` function.

Example:

```python
username = "Hamdaan"
attempts = 12
response_time = 2.45
access_granted = True

print(type(username))
print(type(attempts))
print(type(response_time))
print(type(access_granted))
```

The `type()` function tells me whether a value is a string, integer, float or Boolean.

## 5. Type Conversion

Type conversion is the process of changing a value from one data type to another.

I learned that Python provides different built-in functions for this:

| Function | Use |
|---|---|
| `int()` | Converts a compatible value to an integer |
| `float()` | Converts a compatible value to a float |
| `str()` | Converts a value to a string |
| `bool()` | Converts a value to a Boolean |

### Converting to an Integer

```python
device_count = "45"

device_count = int(device_count)

print(device_count)
print(type(device_count))
```

The value was initially a string. Using `int()` converts it into an integer.

### Converting to a Float

```python
storage_capacity = "256.75"

storage_capacity = float(storage_capacity)

print(storage_capacity)
```

### Converting to a String

```python
employee_id = 50821

employee_id = str(employee_id)

print(employee_id)
print(type(employee_id))
```

### Converting to a Boolean

```python
print(bool(1))
print(bool(0))
print(bool("Python"))
print(bool(""))
```

The output is:

```text
True
False
True
False
```

I learned that zero and empty strings evaluate to `False`, while non-zero numbers and non-empty strings evaluate to `True`.

## 6. Working with User Input

Python has an `input()` function that allows a program to receive information from a user.

One important thing I learned is that `input()` returns a string, even when the user enters a number.

Example:

```python
number_of_devices = input("Enter the number of devices: ")

number_of_devices = int(number_of_devices)

print(number_of_devices + 5)
```

If I enter `10`, Python converts it into an integer before performing the addition.

Without the conversion, Python would treat the input as text rather than a number.

## 7. What I Practised

To understand these concepts better, I worked with variables representing a computer system.

```python
device_name = "Workstation-05"
failed_logins = 12
cpu_usage = 67.5
firewall_active = True

print("Device:", device_name)
print("Failed logins:", failed_logins)
print("CPU usage:", cpu_usage)
print("Firewall active:", firewall_active)
```

I also practised checking data types and converting strings into numbers.

## 8. What I Learned

After completing this section, I can now:

- Create variables and assign values to them.
- Follow Python variable naming rules.
- Identify basic Python data types.
- Use `type()` to check the type of a value.
- Convert values using `int()`, `float()`, `str()` and `bool()`.
- Receive user input using `input()`.
- Understand why type conversion is necessary when working with numerical input.

## 9. Application to Cybersecurity

These concepts provide a foundation for writing security-related Python scripts.

For example, a program that analyses failed login attempts needs to store numerical values and work with user input. Understanding variables and type conversion will help me write such programs correctly as I progress.


I will continue building on these fundamentals by learning how Python performs arithmetic operations, comparisons and logical operations.
