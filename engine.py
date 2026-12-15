W = 24
H = 24

land = [[0] * W for _ in range(H)]
tail = [[0] * W for _ in range(H)]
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
        # Leave a tail on the cell that was just occupied.
        if land[self.y][self.x] != self.id:
            tail[self.y][self.x] = self.id
        self.x = nx
        self.y = ny
        # Capture the land that was just occupied by the bot.
        if land[ny][nx] == self.id and has_tail(self.id):
            capture(self.id)


def has_tail(bot_id):
    # return True if bot_id has any tails
    for y in range(H):
        for x in range(W):
            if tail[y][x] == bot_id:
                return True
    return False

def capture(bot_id):
    # First, the tail becomes land
    for y in range(H):
        for x in range(W):
            if tail[y][x] == bot_id:
                tail[y][x] = 0
                land[y][x] = bot_id

    # Second, floods fill the edges
    outside = set()
    stack = []
    for y in range(H):
        for x in range(W):
            on_edge = (x == 0 or x == W - 1 or y == 0 or y == H - 1)
            if on_edge and land[y][x] != bot_id:
                outside.add((x, y))
                stack.append((x, y))
    while stack:
        x, y = stack.pop()
        for dx, dy in DIRS.values():
            nx, ny = x + dx, y + dy
            if 0 <= nx < W and 0 <= ny < H and (nx, ny) not in outside and land[ny][nx] != bot_id:
                outside.add((nx, ny))
                stack.append((nx, ny))

    # Third, every cell the water never reached becomes the bot's land
    for y in range(H):
        for x in range(W):
            if (x, y) not in outside:
                land[y][x] = bot_id
    print(f"Bot {bot_id} captured territory")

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
            elif tail[y][x] != 0:
                line += "abcd"[tail[y][x] - 1]
            elif land[y][x] == 0:
                line += "."
            else:
                line += str(land[y][x])
        print(line)

bots = [Bot(1, 4, 4, "RIGHT"), Bot(2, 19, 4, "UP")]
for bot in bots:
    give_start_land(land, bot.id, bot.x, bot.y)

route = ["RIGHT"] * 4 + ["DOWN"] * 4 + ["LEFT"] * 4 + ["UP"] * 3
for tick, direction in enumerate(route, start=1):
    bots[0].move(direction)
    if tick == 14:
        print(f"--- after tick {tick}")
        print_map(land, bots)

print(f"--- after tick {len(route)}")
print_map(land, bots)
