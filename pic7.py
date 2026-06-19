# This block of code prints out the picture below in the terminal
n = 7
# Top half (decreasing)
for i in range(n, 0, -1):
    print(" " * (n - i) + "* " * i)
# Bottom half (increasing)
for i in range(2, n + 1):
    print(" " * (n - i) + "* " * i)
