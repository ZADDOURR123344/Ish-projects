import time, sys, os
os.system("clear")
src = open("rose3.py").read()
art = eval(src[src.index("["):src.index("]")+1])
colors = {"R":91, "P":95, "D":31, "G":32}
for row in art:
    for _ in range(2):
        for ch in row:
            if ch == ".":
                sys.stdout.write("  ")
            else:
                sys.stdout.write(f"\033[{colors[ch]}m██")
            sys.stdout.flush()
            time.sleep(0.008)
        print("\033[0m")
