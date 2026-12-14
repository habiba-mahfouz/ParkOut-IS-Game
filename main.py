"""main.py  --  everyone: the Game class, mouse events and the main loop.

Run the game with:   python main.py
"""

import sys

import pygame

from constants import W, H, WINDOW_SIZE, CELL
from levels import LEVELS
from board import get_initial_state
from rules import get_movement_bounds, is_goal_state
from solver import astar
from ui import GameUI


class Game(GameUI):
    def __init__(self):
        pygame.display.set_mode(WINDOW_SIZE, pygame.RESIZABLE)
        self.screen = pygame.Surface((W, H))
        pygame.display.set_caption("ParkOut")

        self.init_ui()  # fonts, buttons, images (ui.py)

        self.screen_mode = "splash"
        self.level = "Easy"
        self.help_open = False
        self.mouse_pos = None
        self.pressed_button = None
        self.load_level(self.level)

    def load_level(self, name):
        self.level = name
        self.cars = LEVELS[name]
        self.initial_state = get_initial_state(self.cars)
        self.reset()

    def reset(self):
        self.state = self.initial_state.copy()
        self.moves = 0
        self.drag = None
        self.started = False
        self.solved = False
        self.solve_requested = False
        self.solving = False
        self.no_solution = False
        self.solution_path = None
        self.solution_index = 0
        self.last_move_time = 0
        self.explored_count = 0

    # The Solve button always uses the A* algorithm (solver.py).
    def solve(self):
        if self.solving or self.solved:
            return

        self.solve_requested = True
        self.no_solution = False
        self.solution_path = None
        self.solution_index = 0

        solution, self.explored_count = astar(self.cars, self.state)

        if solution is not None:
            self.solution_path = solution
            self.solving = True
            self.last_move_time = pygame.time.get_ticks()

            print("A* found a solution!")
            print("Number of moves:", len(solution) - 1)
            print("Explored states:", self.explored_count)
            print("Solution path:", solution)
        else:
            self.no_solution = True
            print("No solution found!")

    def move_to_next_solution_state(self):
        if self.solution_path is None:
            return

        if self.solution_index >= len(self.solution_path) - 1:
            return

        self.solution_index += 1
        self.state = list(self.solution_path[self.solution_index])
        self.moves += 1

    def update_solver(self):
        if not self.solving:
            return

        current_time = pygame.time.get_ticks()

        if current_time - self.last_move_time >= 500:
            self.move_to_next_solution_state()
            self.last_move_time = current_time

            if self.solution_index >= len(self.solution_path) - 1:
                self.solving = False
                self.solved = True

    def mouse_down(self, pos):
        self.mouse_pos = pos
        self.pressed_button = None

        if self.help_open:
            if self.modal_close.collidepoint(pos):
                self.help_open = False
            elif self.modal_cta.collidepoint(pos):
                self.help_open = False
                self.started = True
            return

        if self.screen_mode == "splash":
            if self.splash_play_button.collidepoint(pos):
                self.screen_mode = "game"
                self.started = True
            return

        if self.help_button.collidepoint(pos):
            self.pressed_button = "help"
            self.help_open = True
            return

        for name, rect in self.tabs.items():
            if rect.collidepoint(pos):
                if name != self.level:
                    self.load_level(name)
                return

        if self.start_button.collidepoint(pos):
            self.pressed_button = "start"
            self.started = True
            self.solve_requested = False
            return
        if self.reset_button.collidepoint(pos):
            self.pressed_button = "reset"
            self.reset()
            return
        if self.solve_button.collidepoint(pos):
            self.pressed_button = "solve"
            self.solve()
            return

        if not self.started or self.solving or self.solved:
            return
        for i in reversed(range(len(self.cars))):
            if self.car_rect(i).collidepoint(pos):
                min_pos, max_pos = get_movement_bounds(self.cars, self.state, i)
                _, _, _, length, horiz = self.cars[i]
                self.drag = {
                    "index": i,
                    "axis": 0 if horiz else 1,
                    "start": pos[0] if horiz else pos[1],
                    "from": self.state[i],
                    "now": self.state[i],
                    "min": min_pos,
                    "max": max_pos,
                }
                return

    def mouse_move(self, pos):
        self.mouse_pos = pos
        if not self.drag or pos is None:
            return
        d = self.drag
        d["now"] = max(d["min"], min(d["max"], d["from"] + (pos[d["axis"]] - d["start"]) / CELL))

    def mouse_up(self):
        self.pressed_button = None
        if not self.drag:
            return
        i = self.drag["index"]
        pos = round(self.drag["now"])
        if pos != self.state[i]:
            self.state[i] = pos
            self.moves += 1
            # the player freed the red car -> the level is solved
            if is_goal_state(self.cars, self.state):
                self.solved = True
        self.drag = None

    def run(self):
        clock = pygame.time.Clock()
        while True:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                    if self.help_open:
                        self.help_open = False
                    continue
                pos = self.canvas_position(event.pos) if hasattr(event, "pos") else None
                if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1 and pos is not None:
                    self.mouse_down(pos)
                elif event.type == pygame.MOUSEMOTION:
                    self.mouse_pos = pos
                    if pos is not None:
                        self.mouse_move(pos)
                elif event.type == pygame.MOUSEBUTTONUP and event.button == 1:
                    self.mouse_up()

            self.update_solver()
            self.draw()
            self.present()
            clock.tick(60)


def main():
    pygame.init()
    Game().run()


if __name__ == "__main__":
    main()