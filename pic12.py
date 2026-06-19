# This block of code prints out the picture below in the terminal
n = 5
for i in range(n, 0, -1):
    spaces = " " * (n - i)
    stars = "* " * i
    gap = "  " * (n - i)
    print(spaces + stars + gap + stars)
