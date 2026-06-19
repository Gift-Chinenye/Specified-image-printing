# This block of code prints out the picture below in the terminal
n = 5
# Upper part including the tip
for i in range(1, n + 1):
    print("  " * (n - i) + "* " * i)
# Lower part
for i in range(n - 1, 0, -1):
    print("  " * (n - i) + "* " * i)
