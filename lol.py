import sys
colors = [31,33,32,36,34,35]
for i, line in enumerate(sys.stdin):
    print(f"\033[{colors[i % len(colors)]}m{line}", end="")
print("\033[0m")
