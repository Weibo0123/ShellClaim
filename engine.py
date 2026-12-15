W = 24
H = 24

land = [[0] * W for _ in range(H)]

DIRS = {"UP": (0, -1), "DOWN": (0, 1), "LEFT": (-1, 0), "RIGHT": (1, 0)}

class Bot:
    # Everything about bots.
    def __init__(self, bot_id, x, y, direction):
        self.id = bot_id
        self.x = x
        self.y = y
        self.direction = direction
        self.alive = True

    def move(self, direction):
        # Move the bot in the given direction.
        self.direction = direction
        dx, dy = DIRS[direction]
        nx = self.x + dx
        ny = self.y + dy
        if nx < 0 or nx >= W or ny < 0 or ny >= H:
            self.alive = False
            print(f"Bot {self.id} hit the wall")
            return
        self.x = nx
        self.y = ny

def give_start_land(land, bot_id, cx, cy):
    # Fill the 3x3 square centred on (cx, cy) with bot_id
    for x in range(cx - 1, cx + 2):
        for y in range(cy - 1, cy + 2):
            land[y][x] = bot_id

def print_map(land, bots):
    # Print the map, one row per line
    for y in range(H):
        line = ""
        for x in range(W):
            letter = ""
            for bot in bots:
                if bot.alive and bot.x == x and bot.y == y:
                    letter = "ABCD"[bot.id - 1]
            if letter != "":
                line += letter
            elif land[y][x] == 0:
                line += "."
            else:
                line += str(land[y][x])
        print(line)

bots = [Bot(1, 4, 4, "RIGHT"), Bot(2, 19, 4, "UP")]
for bot in bots:
    give_start_land(land, bot.id, bot.x, bot.y)

for tick in range(1, 7):
    print(f"--- tick {tick}")
    for bot in bots:
        if bot.alive:
            bot.move(bot.direction)

print_map(land, bots)
