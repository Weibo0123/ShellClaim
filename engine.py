W = 24
H = 24

land = [[0] * W for _ in range(H)]

def give_start_land(land, bot_id, cx, cy):
    # Fill the 3x3 square centred on (cx, cy) with bot_id
    for x in range(cx - 1, cx + 2):
        for y in range(cy - 1, cy + 2):
            land[y][x] = bot_id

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