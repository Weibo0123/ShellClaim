import json

W = 24
H = 24

DIRS = {"UP": (0, -1), "DOWN": (0, 1), "LEFT": (-1, 0), "RIGHT": (1, 0)}

class Game:
    def __init__(self):
        self.land = [[0] * W for _ in range(H)]
        self.tail = [[0] * W for _ in range(H)]
        self.events = []
        self.bots = []

    def print_map(self):
        # Print the map, one row per line
        for y in range(H):
            line = ""
            for x in range(W):
                letter = ""
                for bot in self.bots:
                    if bot.alive and bot.x == x and bot.y == y:
                        letter = "ABCD"[bot.id - 1]
                if letter != "":
                    line += letter
                elif self.tail[y][x] != 0:
                    line += "abcd"[self.tail[y][x] - 1]
                elif self.land[y][x] == 0:
                    line += "."
                else:
                    line += str(self.land[y][x])
            print(line)

    def give_start_land(self, bot_id, cx, cy):
        # Fill the 3x3 square centred on (cx, cy) with bot_id
        for x in range(cx - 1, cx + 2):
            for y in range(cy - 1, cy + 2):
                self.land[y][x] = bot_id

    def move(self, bot, direction):
        # Move the bot in the given direction.
        bot.direction = direction
        dx, dy = DIRS[direction]
        nx = bot.x + dx
        ny = bot.y + dy
        if nx < 0 or nx >= W or ny < 0 or ny >= H:
            self.eliminate(bot, "hit the wall")
            return
        # Leave a tail on the cell we are leaving, unless it is our own land
        if self.land[bot.y][bot.x] != bot.id:
            self.tail[bot.y][bot.x] = bot.id
        bot.x = nx
        bot.y = ny
        # Back on our own land with a tail behind us: capture
        if self.land[ny][nx] == bot.id and self.has_tail(bot.id):
            self.capture(bot.id)

    def has_tail(self, bot_id):
        # return True if bot_id has any tails
        for y in range(H):
            for x in range(W):
                if self.tail[y][x] == bot_id:
                    return True
        return False

    def capture(self, bot_id):
        # First, the tail becomes land
        for y in range(H):
            for x in range(W):
                if self.tail[y][x] == bot_id:
                    self.tail[y][x] = 0
                    self.land[y][x] = bot_id

        # Second, floods fill the edges
        outside = set()
        stack = []
        for y in range(H):
            for x in range(W):
                on_edge = (x == 0 or x == W - 1 or y == 0 or y == H - 1)
                if on_edge and self.land[y][x] != bot_id:
                    outside.add((x, y))
                    stack.append((x, y))
        while stack:
            x, y = stack.pop()
            for dx, dy in DIRS.values():
                nx, ny = x + dx, y + dy
                if 0 <= nx < W and 0 <= ny < H and (nx, ny) not in outside and self.land[ny][nx] != bot_id:
                    outside.add((nx, ny))
                    stack.append((nx, ny))

        # Third, every cell the water never reached becomes the bot's land
        for y in range(H):
            for x in range(W):
                if (x, y) not in outside:
                    self.land[y][x] = bot_id
        self.events.append(f"Bot {bot_id} captured territory")


    def eliminate(self, bot, reason):
        # Eliminate a bot from the game, mark its land and tail as free and add an event
        bot.alive = False
        for y in range(H):
            for x in range(W):
                if self.land[y][x] == bot.id:
                    self.land[y][x] = 0
                if self.tail[y][x] == bot.id:
                    self.tail[y][x] = 0

        self.events.append(f"Bot {bot.id} eliminated ({reason})")

    def cell_token(self, x, y):
        result = ""
        if not self.in_bounds(x, y):
            return "###"
        land_owner = self.land_ower(x, y)
        result += str(land_owner)
        tail_owner = self.tail_ower(x, y)
        result += str(tail_owner)
        has_bot = self.has_bot(x, y)
        result += str(has_bot)
        return result

    def make_frame(self, tick):
        # Snapshot of the game state
        return {
            "t": tick,
            "land": encode_grid(self.land),
            "tail": encode_grid(self.tail),
            "bots": [
                {"id": b.id, "x": b.x, "y": b.y, "dir": b.direction,
                 "inf": False, "alive": b.alive, "score": 0, "forged": []}
                for b in self.bots
            ],
            "events": list(self.events),
        }

    def in_bounds(self, x, y):
        # Return True if the coordinates are inside the map bounds.
        return (0 <= x < W and 0 <= y < H)

    def land_ower(self, x, y):
        # Return the id of the landowner at (x, y), or "-" if the cell is unowned.
        if self.land[y][x] == 0:
            return "-"
        return self.land[y][x]

    def tail_ower(self, x, y):
        # Return the id of the tail owner at (x, y), or "-" if the cell is unowned.
        if self.tail[y][x] == 0:
            return "-"
        return self.tail[y][x]

    def has_bot(self, x, y):
        # Return the id of the alive bot at (x, y), or "-" if there is none.
        for bot in self.bots:
            if bot.alive and bot.x == x and bot.y == y:
                return bot.id
        return "-"

class Bot:
    # Everything about bots.
    def __init__(self, bot_id, x, y, direction):
        self.id = bot_id
        self.x = x
        self.y = y
        self.direction = direction
        self.alive = True




def encode_grid(grid):
    # Turn a 2D grid into one string: "." for 0, the number otherwise
    text = ""
    for row in grid:
        for cell in row:
            text += "." if cell == 0 else str(cell)
    return text

game = Game()

game.bots = [Bot(1, 4, 4, "RIGHT"), Bot(2, 19, 4, "UP")]
for bot in game.bots:
    game.give_start_land(bot.id, bot.x, bot.y)

frames = [game.make_frame(0)]          # tick 0: the starting position
route = ["RIGHT"] * 4 + ["DOWN"] * 4 + ["LEFT"] * 4 + ["UP"] * 3
for tick, direction in enumerate(route, start=1):
    game.events.clear()                       # start this tick with no events
    game.move(game.bots[0] ,direction)
    if game.bots[1].alive:
       game.move(game.bots[1], "UP")
    frames.append(game.make_frame(tick))

replay = {
    "w": W, "h": H, "seed": 0,
    "bots": [{"id": b.id, "name": f"bot{b.id}"} for b in game.bots],
    "result": [],
    "frames": frames,
}
with open("replay.json", "w") as f:
    json.dump(replay, f)
print("Saved", len(frames), "frames to replay.json")
