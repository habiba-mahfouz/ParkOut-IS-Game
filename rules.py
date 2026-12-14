from constants import N

def is_valid_state(cars, state):
    if len(state) != len(cars):
        return False

    board = [[0 for _ in range(N)] for _ in range(N)]

    for i, car in enumerate(cars):
        color, col, row, length, horiz = car
        pos = state[i]

        if pos < 0 or pos + length > N:
            return False

        for j in range(length):
            if horiz:
                r, c = row, pos + j
            else:
                r, c = pos + j, col

            if board[r][c] != 0:
                return False

            board[r][c] = i + 1

    return True


def get_successors(cars, state):
    successors = []

    for i, car in enumerate(cars):
        length = car[3]
        current_pos = state[i]

        for direction in (-1, 1):
            pos = current_pos + direction

            while 0 <= pos <= N - length:
                new_state = list(state)
                new_state[i] = pos

                if not is_valid_state(cars, new_state):
                    break

                successors.append(tuple(new_state))
                pos += direction

    return successors


def is_goal_state(cars, state):
    for i, car in enumerate(cars):
        color, col, row, length, horiz = car

        if color == "red":
            return horiz and state[i] + length == N

    return False


def get_movement_bounds(cars, state, index):
    current_pos = state[index]
    length = cars[index][3]

    min_pos = current_pos
    max_pos = current_pos

    # Check movement to the left or up
    for pos in range(current_pos - 1, -1, -1):
        test_state = list(state)
        test_state[index] = pos

        if not is_valid_state(cars, test_state):
            break

        min_pos = pos

    # Check movement to the right or down
    for pos in range(current_pos + 1, N - length + 1):
        test_state = list(state)
        test_state[index] = pos

        if not is_valid_state(cars, test_state):
            break

        max_pos = pos

    return min_pos, max_pos
