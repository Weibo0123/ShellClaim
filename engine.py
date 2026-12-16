import json

W = 24
H = 24

land = [[0] * W for _ in range(H)]
tail = [[0] * W for _ in range(H)]
DIRS = {"UP": (0, -1), "DOWN": (0, 1), "LEFT": (-1, 0), "RIGHT": (1, 0)}

events = []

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
            eliminate(self, "hit the wall")
            return
        # Leave a tail on the cell we are leaving, unless it is our own land
        if land[self.y][self.x] != self.id:
            tail[self.y][self.x] = self.id
        self.x = nx
        self.y = ny
        # Back on our own land with a tail behind us: capture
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
    events.append(f"Bot {bot_id} captured territory")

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

def encode_grid(grid):
    # Turn a 2D grid into one string: "." for 0, the number otherwise
    text = ""
    for row in grid:
        for cell in row:
            text += "." if cell == 0 else str(cell)
    return text

def make_frame(tick, bots):
    # Snapshot of the game state
    return {
        "t": tick,
        "land": encode_grid(land),
        "tail": encode_grid(tail),
        "bots": [
            {"id":b.id, "x":b.x, "y":b.y, "dir":b.direction,
             "inf": False, "alive":b.alive, "score": 0, "forged": []}
            for b in bots
        ],
        "events": list(events),
    }

def eliminate(bot, reason):
    # Eliminate a bot from the game, mark its land and tail as free and add an event
    bot.alive = False
    for y in range(H):
        for x in range(W):
            if land[y][x] == bot.id:
                land[y][x] = 0
            if tail[y][x] == bot.id:
                tail[y][x] = 0

    events.append(f"Bot {bot.id} eliminated ({reason})")

bots = [Bot(1, 4, 4, "RIGHT"), Bot(2, 19, 4, "UP")]
for bot in bots:
    give_start_land(land, bot.id, bot.x, bot.y)

frames = [make_frame(0, bots)]          # tick 0: the starting position
route = ["RIGHT"] * 4 + ["DOWN"] * 4 + ["LEFT"] * 4 + ["UP"] * 3
for tick, direction in enumerate(route, start=1):
    events.clear()                       # start this tick with no events
    bots[0].move(direction)
    if bots[1].alive:
        bots[1].move("UP")
    frames.append(make_frame(tick, bots))

replay = {
    "w": W, "h": H, "seed": 0,
    "bots": [{"id": b.id, "name": f"bot{b.id}"} for b in bots],
    "result": [],
    "frames": frames,
}
with open("replay.json", "w") as f:
    json.dump(replay, f)
print("Saved", len(frames), "frames to replay.json")
