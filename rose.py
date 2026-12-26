import time

rose = [
r"          _  _          ",
r"        _( \/ )_        ",
r"       /  \  /  \       ",
r"      |    \/    |      ",
r"      |  .-\"\"-.  |      ",
r"       \ /  _  \ /       ",
r"        |  ( )  |        ",
r"         \ '-' /         ",
r"          \___/          ",
]

stem = [
r"           ||           ",
r"      __   ||           ",
r"     /  \  ||           ",
r"     \__/  ||   __      ",
r"           ||  /  \     ",
r"           ||  \__/     ",
r"           ||           ",
r"           ||           ",
]

print("\033[31m")
for line in rose:
    print(line)
    time.sleep(0.4)

print("\033[32m")
for line in stem:
    print(line)
    time.sleep(0.4)

print("\033[35m    For you, Abdo")
print("\033[0m")
