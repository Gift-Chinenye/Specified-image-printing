# This block of code prints out the picture below in the terminal

for z in range(4):
    for a in range(1 + z):
        print("#", end = " ")
    print()
for z in range(4):
    for a in range(4 - z):
        print("#", end = " ")
    print("#")
print("#")