W = 24
H = 24

land = [[0] * W for _ in range(H)]

DIRS = {"UP": (0, -1), "DOWN": (0, 1), "LEFT": (-1, 0), "RIGHT": (1, 0)}

class Bot:
    def __init__(self, bot_id, x, y, direction):
        self.id = bot_id
        self.x = x
        self.y = y
        self.direction = direction
        self.alive = True


def print_map(land):
    # Print the map, one row per line
    for row in land:
        line = ""
        for cell in row:
            if cell == 0:
                line += "."
            else:
                line += str(cell)
        print(line)

give_start_land(land, 1, 4, 4)
give_start_land(land, 2, 19, 4)
print(land[4][4])
print(land[0][0])
print_map(land)