import time, sys

# R = أحمر, P = وردي, D = أحمر غامق, G = أخضر, . = خاوي
art = [
"......DDDDDD......",
"....DDRRRRRRDD....",
"...DRPPPPPPPPRD...",
"..DRPPDDDDDDPPRD..",
"..RPPD......DPPR..",
".DRPD..DDDD..DPRD.",
".DRP..DRRRRD..PRD.",
"..RP.DRPPPPRD.PR..",
"..DRPDRP..PRDPRD..",
"...DRRPPPPPPRRD...",
"....DDRRRRRRDD....",
"......DDDDDD......",
".........GG.......",
"..GGG....GG.......",
".GGGGG...GG..GGG..",
"..GGG....GG.GGGGG.",
".........GG..GGG..",
".........GG.......",
".........GG.......",
".........GG.......",
]

colors = {"R":91, "P":95, "D":31, "G":32}

for row in art:
    for ch in row:
        if ch == ".":
            sys.stdout.write("  ")
        else:
            sys.stdout.write(f"\033[{colors[ch]}m██")
        sys.stdout.flush()
        time.sleep(0.015)
    print("\033[0m")
