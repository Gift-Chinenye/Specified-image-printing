# This block of code prints out the picture below in the terminal

for x in range(8):
    for y in range(8 - x - 1):
        print(" ", end = "")
    for z in range(2 * x + 1):
        print("#", end = "")
    print()

for x in range(8 - 1):
    for y in range(x + 1):
        print(" ", end = "")
    for z in range(2* (8 - x - 2) + 1):
        print("#", end = "")
    print()