import heapq

from constants import N
from board import create_board
from rules import get_successors, is_goal_state


def heuristic(cars, state):
    red_index = None

    for i, car in enumerate(cars):
        if car[0] == "red":
            red_index = i
            break

    if red_index is None:
        return 0

    _, col, row, length, horiz = cars[red_index]

    if not horiz:
        return 0

    board = create_board(cars, state)
    red_end = state[red_index] + length

    blocking_cars = set()

    for c in range(red_end, N):
        car_index = board[row][c] - 1

        if car_index >= 0:
            blocking_cars.add(car_index)

    return len(blocking_cars)


def astar(cars, start_state):

    start_state = tuple(start_state)

    priority_queue = []
    heapq.heappush(
        priority_queue,
        (heuristic(cars, start_state), 0, start_state)
    )

    g_score = {start_state: 0}
    parent = {start_state: None}
    explored_count = 0

    while priority_queue:
        _, current_cost, current_state = heapq.heappop(priority_queue)

        if current_cost != g_score.get(current_state):
            continue

        explored_count += 1

        if is_goal_state(cars, current_state):
            path = []

            while current_state is not None:
                path.append(current_state)
                current_state = parent[current_state]

            path.reverse()
            return path, explored_count

        for next_state in get_successors(cars, current_state):
            tentative_g = current_cost + 1

            if tentative_g < g_score.get(next_state, float("inf")):
                g_score[next_state] = tentative_g
                parent[next_state] = current_state

                f_score = tentative_g + heuristic(cars, next_state)

                heapq.heappush(
                    priority_queue,
                    (f_score, tentative_g, next_state)
                )

    return None, explored_count
