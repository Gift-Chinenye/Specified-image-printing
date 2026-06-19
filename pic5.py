n = 5

# Upper half (increasing wings)
for i in range(1, n + 1):
    if i == n:
        print("* " * (n - 1) + " *  " + "* " * (n - 1))
    else:
        print("* " * i + "    " * (n - i) + "* " * i)

# Lower half (decreasing wings)
for i in range(n - 1, 0, -1):
    print("* " * i + "    " * (n - i) + "* " * i)