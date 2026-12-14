
from time import perf_counter

from board import get_initial_state
from levels import LEVELS
from rules import is_valid_state, is_goal_state
from solver import astar


def path_to_steps(cars, path):
    """
    Convert a path into readable movement steps.
    Each step: (color, direction, old_position, new_position)
    """

    if not path or len(path) < 2:
        return []

    steps = []

    for previous_state, next_state in zip(path, path[1:]):

        if len(previous_state) != len(cars):
            raise ValueError("Invalid previous state.")

        if len(next_state) != len(cars):
            raise ValueError("Invalid next state.")

        changed = [
            i for i in range(len(cars))
            if previous_state[i] != next_state[i]
        ]

        if len(changed) != 1:
            raise ValueError("Each step must move exactly one car.")

        car_index = changed[0]

        color, col, row, length, horiz = cars[car_index]

        old_position = previous_state[car_index]
        new_position = next_state[car_index]

        if horiz:
            direction = "right" if new_position > old_position else "left"
        else:
            direction = "down" if new_position > old_position else "up"

        steps.append((
            color,
            direction,
            old_position,
            new_position
        ))

    return steps


def verify_path(cars, path):
    """Verify that a path is legal and reaches the goal."""

    if not path:
        return False

    initial_state = get_initial_state(cars)

    if tuple(path[0]) != tuple(initial_state):
        return False

    for state in path:

        if len(state) != len(cars):
            return False

        if not is_valid_state(cars, state):
            return False

    for previous_state, next_state in zip(path, path[1:]):

        changed = [
            i for i in range(len(cars))
            if previous_state[i] != next_state[i]
        ]

        if len(changed) != 1:
            return False

        car_index = changed[0]

        old_position = previous_state[car_index]
        new_position = next_state[car_index]

        step = 1 if new_position > old_position else -1

        for position in range(
            old_position + step,
            new_position + step,
            step
        ):

            intermediate_state = list(previous_state)
            intermediate_state[car_index] = position

            if not is_valid_state(cars, intermediate_state):
                return False

    return is_goal_state(cars, path[-1])


def evaluate_level(name):
    """Evaluate one level using A*."""

    if name not in LEVELS:
        raise ValueError(f"Unknown level: {name}")

    cars = LEVELS[name]

    initial_state = get_initial_state(cars)

    start_time = perf_counter()

    path, explored_states = astar(cars, initial_state)

    execution_time = perf_counter() - start_time

    if path is None:
        return None, explored_states, execution_time

    if not verify_path(cars, path):
        raise RuntimeError(f"Invalid path for level: {name}")

    moves = len(path) - 1

    return moves, explored_states, execution_time


def evaluate_all():
    """Evaluate all levels and print their performance."""

    results = {}

    print("\n========== A* EVALUATION ==========\n")

    print(
        f"{'Level':<12}"
        f"{'Moves':<12}"
        f"{'Explored States':<20}"
        f"{'Execution Time'}"
    )

    print("-" * 65)

    for name in LEVELS:

        moves, explored_states, execution_time = evaluate_level(name)

        results[name] = {
            "Moves": moves,
            "Explored States": explored_states,
            "Execution Time": execution_time
        }

        moves_text = str(moves) if moves is not None else "No solution"

        print(
            f"{name:<12}"
            f"{moves_text:<12}"
            f"{explored_states:<20}"
            f"{execution_time:.6f} seconds"
        )

    print("\n===================================\n")

    return results


if __name__ == "__main__":
    evaluate_all()
