# This block of code prints out the picture below in the terminal
n = 5
for i in range(n, 0, -1):
    print("  " * (n - i) + "* " * i)