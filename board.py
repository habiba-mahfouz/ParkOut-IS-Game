from constants import N


def get_initial_state(cars):
    """Starting position of every car, taken from the level definition."""
    return [c[1] if c[4] else c[2] for c in cars]


def create_board(cars, state):
    board = [[0 for _ in range(N)] for _ in range(N)]

    for i, car in enumerate(cars):
        color, col, row, length, horiz = car
        pos = state[i]

        for j in range(length):
            if horiz:
                board[row][pos + j] = i + 1
            else:
                board[pos + j][col] = i + 1

    return board


def get_state_key(state):
    """Hashable version of a state (used for visited sets / dictionaries)."""
    return tuple(state)


def get_car_position(cars, state, index):
    """Return (row, col) of the car's top-left cell, or None if bad index."""
    if index < 0 or index >= len(cars):
        return None

    color, col, row, length, horiz = cars[index]
    pos = state[index]

    if horiz:
        return row, pos

    return pos, col
