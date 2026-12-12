import sys
from turtle import pos
import pygame
from pathlib import Path

W, H = 1294, 768
WINDOW_SIZE = (1050, 623)
N, CELL = 6, 86
BX, BY = 120, 169
LOGO_RADIUS = 4
FONT_NAME = "Segoe UI"

BG = (248, 250, 249)
SURFACE = (255, 255, 255)
SURFACE_ALT = (242, 247, 245)
DARK = (16, 38, 34)
MUTED = (66, 92, 85)
GREEN = (12, 136, 106)
MINT = (229, 247, 239)
MINT_BORDER = (186, 226, 209)
HOVER_GRAY = (241, 245, 243)
BORDER_SOFT = (221, 230, 226)
GRID_A = (255, 255, 255)
GRID_B = (246, 250, 248)
GRID_LINE = (218, 230, 225)
YELLOW = (252, 198, 48)
YELLOW_DARK = (216, 158, 24)
EXIT_BROWN = (92, 62, 18)
PALE_YELLOW = (255, 247, 214)
PALE_YELLOW_BORDER = (238, 222, 164)
RED = (226, 72, 56)
RED_HOVER = (210, 58, 42)
RED_ACTIVE = (186, 46, 32)
WHITE = (255, 255, 255)

CAR_THEMES = {
    "orange": ((245, 142, 48), (196, 98, 20), (255, 194, 132)),
    "red": ((230, 74, 58), (176, 42, 30), (255, 156, 144)),
    "gray": ((178, 186, 194), (128, 136, 144), (224, 230, 235)),
    "blue": ((74, 146, 228), (42, 98, 172), (160, 202, 248)),
    "yellow": ((248, 198, 48), (196, 146, 18), (255, 230, 142)),
    "teal": ((58, 186, 166), (30, 134, 118), (154, 232, 218)),
    "purple": ((156, 110, 218), (108, 66, 166), (208, 180, 244)),
    "green": ((122, 194, 80), (78, 144, 42), (186, 232, 156)),
}

LEVELS = {
    "Easy": [
        ("orange", 0, 1, 2, True),
        ("red", 0, 2, 2, True),
        ("gray", 2, 2, 2, False),
        ("blue", 4, 1, 2, False),
        ("yellow", 1, 4, 2, True),
    ],
    "Medium": [
        ("orange", 0, 1, 2, True),
        ("red", 0, 2, 2, True),
        ("teal", 0, 3, 2, False),
        ("gray", 2, 2, 2, False),
        ("purple", 3, 1, 3, False),
        ("blue", 4, 1, 2, False),
        ("yellow", 1, 4, 2, True),
        ("green", 3, 4, 2, True),
    ],
    "Hard": [
        ("purple", 1, 0, 3, True),
        ("orange", 0, 1, 2, True),
        ("red", 0, 2, 2, True),
        ("teal", 0, 3, 2, False),
        ("gray", 2, 2, 2, False),
        ("purple", 3, 1, 3, False),
        ("blue", 4, 1, 2, False),
        ("green", 5, 1, 2, False),
        ("yellow", 1, 4, 2, True),
        ("green", 3, 4, 2, True),
        ("blue", 2, 5, 3, True),
    ],
}


class Game:
    def __init__(self):
        pygame.display.set_mode(WINDOW_SIZE, pygame.RESIZABLE)
        self.screen = pygame.Surface((W, H))
        pygame.display.set_caption("ParkOut")

        self.title_font = pygame.font.SysFont(FONT_NAME, 30, bold=True)
        self.heading_font = pygame.font.SysFont(FONT_NAME, 36, bold=True)
        self.button_font = pygame.font.SysFont(FONT_NAME, 20, bold=True)
        self.body_font = pygame.font.SysFont(FONT_NAME, 17, bold=False)
        self.small_font = pygame.font.SysFont(FONT_NAME, 15, bold=True)

        self.help_button = pygame.Rect(1118, 45, 142, 48)
        self.start_button = pygame.Rect(837, 456, 423, 74)
        self.reset_button = pygame.Rect(837, 542, 205, 74)
        self.solve_button = pygame.Rect(1055, 542, 205, 74)
        self.splash_play_button = pygame.Rect(483, 560, 328, 74)

        self.logo_icon_rect = pygame.Rect(34, 48, 44, 44)
        self.exit_rect = pygame.Rect(BX + N * CELL + 14, BY + 2 * CELL + 2, 114, 82)

        self.start_icon_rect = self._centered_icon_rect(self.start_button, 22, 12, "Start")
        self.reset_icon_rect = self._centered_icon_rect(self.reset_button, 24, 10, "Reset")
        self.solve_icon_rect = self._centered_icon_rect(self.solve_button, 24, 10, "Solve")

        asset_dir = Path(__file__).resolve().parent / "assets"
        splash_path = asset_dir / "splash_bg.jpg"
        if splash_path.exists():
            splash_raw = pygame.image.load(splash_path).convert()
            self.splash_bg = pygame.transform.smoothscale(splash_raw, (W, H))
        else:
            self.splash_bg = None

        logo_path = asset_dir / "logo.jpg"
        if logo_path.exists():
            logo_raw = pygame.image.load(logo_path).convert_alpha()
            lw, lh = logo_raw.get_size()
            side = min(lw, lh)
            square_crop = logo_raw.subsurface(
                pygame.Rect((lw - side) // 2, (lh - side) // 2, side, side)
            ).copy()
            scaled_logo = pygame.transform.smoothscale(square_crop, self.logo_icon_rect.size)
            self.logo_img = self._round_surface(scaled_logo, LOGO_RADIUS)
        else:
            self.logo_img = None

        self.icons = {}
        play_path = asset_dir / "play.png"
        if play_path.exists():
            play_raw = pygame.image.load(play_path).convert_alpha()
            self.icons["play"] = pygame.transform.smoothscale(play_raw, self.start_icon_rect.size)

        reset_path = asset_dir / "reset.png"
        if reset_path.exists():
            reset_raw = pygame.image.load(reset_path).convert_alpha()
            self.icons["reset"] = pygame.transform.smoothscale(reset_raw, self.reset_icon_rect.size)

        solve_path = asset_dir / "solve.png"
        if solve_path.exists():
            solve_raw = pygame.image.load(solve_path).convert_alpha()
            self.icons["solve"] = pygame.transform.smoothscale(solve_raw, self.solve_icon_rect.size)

        self.tabs = {
            name: pygame.Rect(857 + i * 126, 246, 124, 44)
            for i, name in enumerate(LEVELS)
        }
        self.modal = pygame.Rect(347, 94, 600, 580)
        self.modal_close = pygame.Rect(894, 124, 36, 36)
        self.modal_cta = pygame.Rect(379, 600, 536, 50)

        self.screen_mode = "splash"
        self.level = "Easy"
        self.help_open = False
        self.mouse_pos = None
        self.pressed_button = None
        self.load_level(self.level)

    @staticmethod
    def _round_surface(surface, radius):
        w, h = surface.get_size()
        rounded = surface.copy().convert_alpha()
        mask = pygame.Surface((w, h), pygame.SRCALPHA)
        mask.fill((0, 0, 0, 0))
        pygame.draw.rect(mask, (255, 255, 255, 255), (0, 0, w, h), border_radius=radius)
        rounded.blit(mask, (0, 0), special_flags=pygame.BLEND_RGBA_MIN)
        return rounded

    def _centered_icon_rect(self, btn_rect, icon_size, gap, label):
        group_w = icon_size + gap + self.button_font.size(label)[0]
        return pygame.Rect(
            btn_rect.centerx - group_w // 2,
            btn_rect.centery - icon_size // 2,
            icon_size,
            icon_size,
        )

    def load_level(self, name):
        self.level = name
        self.cars = LEVELS[name]
        self.initial_state = [c[1] if c[4] else c[2] for c in self.cars]
        self.reset()

    def car_rect(self, index, position=None):
        _, col, row, length, horiz = self.cars[index]
        pos = self.state[index] if position is None else position
        c, r = (pos, row) if horiz else (col, pos)
        long_side, short_side = length * CELL - 8, CELL - 8
        return pygame.Rect(
            round(BX + c * CELL + 4),
            round(BY + r * CELL + 4),
            long_side if horiz else short_side,
            short_side if horiz else long_side,
        )
    def create_board(self, state=None):
     if state is None:
        state = self.state

     board = [[0 for _ in range(N)] for _ in range(N)]

     for i, car in enumerate(self.cars):
        color, col, row, length, horiz = car
        pos = state[i]

        for j in range(length):
            if horiz:
                board[row][pos + j] = i + 1
            else:
                board[pos + j][col] = i + 1

     return board
    def get_state_key(self, state=None):
     if state is None:
        state = self.state

     return tuple(state)
    def get_successors(self, state=None):
     if state is None:
        state = self.state

     successors = []

     for i, car in enumerate(self.cars):
        length = car[3]
        current_pos = state[i]

        for direction in (-1, 1):
            pos = current_pos + direction

            while 0 <= pos <= N - length:
                new_state = list(state)
                new_state[i] = pos

                if not self.is_valid_state(new_state):
                    break

                successors.append(tuple(new_state))
                pos += direction

     return successors
    def is_goal_state(self, state=None):
     if state is None:
        state = self.state

     for i, car in enumerate(self.cars):
        color, col, row, length, horiz = car

        if color == "red":
            return horiz and state[i] + length == N

     return False
    def get_car_position(self, index, state=None):
     if state is None:
        state = self.state

     if index < 0 or index >= len(self.cars):
        return None

     color, col, row, length, horiz = self.cars[index]
     pos = state[index]

     if horiz:
      return row, pos

     return pos, col
    def is_valid_state(self, state):
     if len(state) != len(self.cars):
        return False

     board = [[0 for _ in range(N)] for _ in range(N)]

     for i, car in enumerate(self.cars):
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
    def get_movement_bounds(self, index):
     current_pos = self.state[index]
     length = self.cars[index][3]

     min_pos = current_pos
     max_pos = current_pos

    # Check movement to the left or up
     for pos in range(current_pos - 1, -1, -1):
        test_state = self.state.copy()
        test_state[index] = pos

        if not self.is_valid_state(test_state):
            break

        min_pos = pos

    # Check movement to the right or down
     for pos in range(current_pos + 1, N - length + 1):
        test_state = self.state.copy()
        test_state[index] = pos

        if not self.is_valid_state(test_state):
            break

        max_pos = pos

     return min_pos, max_pos

    def reset(self):
        self.state = self.initial_state.copy()
        self.moves = 0
        self.drag = None
        self.started = False
        self.solved = False
        self.solve_requested = False

    def solve(self):
        self.solve_requested = True

    def red_button_color(self, name, rect):
        state = self.button_state(name, rect)
        return {"hover": RED_HOVER, "active": RED_ACTIVE}.get(state, RED)

    def button_state(self, name, rect, active=False):
        hovered = self.mouse_pos is not None and rect.collidepoint(self.mouse_pos)
        if active or (self.pressed_button == name and hovered):
            return "active"
        return "hover" if hovered else "inactive"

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

        if not self.started:
            return
        for i in reversed(range(len(self.cars))):
            if self.car_rect(i).collidepoint(pos):
                min_pos, max_pos = self.get_movement_bounds(i)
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
        self.drag = None

    def _viewport(self):
        ww, wh = pygame.display.get_surface().get_size()
        scale = min(ww / W, wh / H)
        cw, ch = round(W * scale), round(H * scale)
        return scale, pygame.Rect((ww - cw) // 2, (wh - ch) // 2, cw, ch)

    def canvas_position(self, win_pos):
        scale, area = self._viewport()
        if not area.collidepoint(win_pos):
            return None
        x, y = win_pos
        return round((x - area.x) / scale), round((y - area.y) / scale)

    def present(self):
        win = pygame.display.get_surface()
        _, area = self._viewport()
        win.fill(BG)
        win.blit(pygame.transform.smoothscale(self.screen, area.size), area.topleft)
        pygame.display.flip()

    def text(self, value, font, color, position, anchor="topleft"):
        img = font.render(value, True, color)
        rect = img.get_rect(**{anchor: position})
        self.screen.blit(img, rect)

    def spaced_text(self, value, font, color, position, spacing=0.0):
        x, y = position
        for ch in value:
            img = font.render(ch, True, color)
            self.screen.blit(img, (x, y))
            x += img.get_width() + spacing

    def _card(self, rect, fill=SURFACE, border=BORDER_SOFT, radius=24):
        pygame.draw.rect(self.screen, fill, rect, border_radius=radius)
        if border:
            pygame.draw.rect(self.screen, border, rect, 1, border_radius=radius)

    def rounded_button(
        self, rect, label=None, fill=None, color=DARK, border=None, radius=16,
        icon=None, icon_rect=None, icon_drawer=None,
        label_pos=None, label_anchor="center", gap=12,
    ):
        if fill is not None:
            pygame.draw.rect(self.screen, fill, rect, border_radius=radius)
        if border:
            pygame.draw.rect(self.screen, border, rect, 1, border_radius=radius)

        if icon is not None:
            self.screen.blit(icon, icon_rect.topleft)
        elif icon_drawer is not None and label is not None and label_pos is None:
            icon_w, icon_h = 22, 22
            text_w = self.button_font.size(label)[0]
            total_w = icon_w + gap + text_w
            start_x = rect.centerx - total_w // 2
            ir = pygame.Rect(start_x, rect.centery - icon_h // 2, icon_w, icon_h)
            icon_drawer(ir, color)
            self.text(label, self.button_font, color, (ir.right + gap, rect.centery), "midleft")
            return
        elif icon_drawer is not None:
            icon_drawer(icon_rect or rect, color)

        if label is not None:
            self.text(label, self.button_font, color, label_pos or rect.center, label_anchor)

    def _secondary_button(self, name, rect, active=False):
        state = self.button_state(name, rect, active=active)
        if state == "hover":
            return HOVER_GRAY, GREEN
        if state == "active":
            return (PALE_YELLOW, YELLOW) if active else (MINT, GREEN)
        return SURFACE, BORDER_SOFT

    def _arrow(self, start, end, color, head_dx=8, head_dy=7, width=3):
        pygame.draw.line(self.screen, color, start, end, width)
        pygame.draw.line(self.screen, color, (end[0] - head_dx, end[1] - head_dy), end, width)
        pygame.draw.line(self.screen, color, (end[0] - head_dx, end[1] + head_dy), end, width)

    def _draw_play_icon(self, rect, color):
        cx, cy = rect.center
        pts = [(cx - 5, cy - 8), (cx - 5, cy + 8), (cx + 8, cy)]
        pygame.draw.polygon(self.screen, color, pts)

    def _draw_close_icon(self, rect, color):
        cx, cy = rect.center
        pygame.draw.line(self.screen, color, (cx - 6, cy - 6), (cx + 6, cy + 6), 2)
        pygame.draw.line(self.screen, color, (cx + 6, cy - 6), (cx - 6, cy + 6), 2)

    def _draw_solve_icon(self, rect, color):
        cx, cy = rect.center
        pygame.draw.circle(self.screen, color, (cx, cy - 4), 9, 3)
        pygame.draw.line(self.screen, color, (cx - 4, cy + 7), (cx + 4, cy + 7), 3)
        pygame.draw.line(self.screen, color, (cx - 3, cy + 12), (cx + 3, cy + 12), 3)

    def draw_splash(self):
        if self.splash_bg is not None:
            self.screen.blit(self.splash_bg, (0, 0))
        else:
            self.screen.fill(BG)

        self.rounded_button(
            self.splash_play_button,
            "Let's play!",
            self.red_button_color("splash_play", self.splash_play_button),
            WHITE,
            radius=18,
            icon_drawer=self._draw_play_icon,
        )

    def draw_logo(self):
        if self.logo_img is not None:
            self.screen.blit(self.logo_img, self.logo_icon_rect.topleft)
        else:
            pygame.draw.rect(self.screen, MINT, self.logo_icon_rect, border_radius=LOGO_RADIUS)
            pygame.draw.rect(self.screen, GREEN, self.logo_icon_rect, 2, border_radius=LOGO_RADIUS)

        text_x = self.logo_icon_rect.right + 14
        self.text("PARKOUT", self.title_font, DARK, (text_x, self.logo_icon_rect.y - 6))
        self.spaced_text(
            "Small moves. Big escapes.",
            self.small_font,
            MUTED,
            (text_x, self.logo_icon_rect.y + 30),
            0.0,
        )

    def draw_exit_sign(self, rect, radius=18, text_y=20, arrow_y=52,
                       arrow_left=26, arrow_right=26, head=(9, 8), outlined=True):
        if outlined:
            pygame.draw.rect(self.screen, YELLOW_DARK, rect.move(0, 4), border_radius=radius)
        pygame.draw.rect(self.screen, YELLOW, rect, border_radius=radius)
        if outlined:
            pygame.draw.rect(self.screen, EXIT_BROWN, rect, 2, border_radius=radius)

        self.text("EXIT", self.small_font, EXIT_BROWN, (rect.centerx, rect.y + text_y), "center")
        y = rect.y + arrow_y
        self._arrow((rect.x + arrow_left, y), (rect.right - arrow_right, y), EXIT_BROWN,
                    head_dx=head[0], head_dy=head[1], width=3)

    def draw_vehicle(self, rect, color_name, length, horiz):
        base, dark, hi = CAR_THEMES.get(color_name, CAR_THEMES["gray"])
        tire_color = (34, 38, 42)
        glass_color = (48, 66, 78)
        glass_hi = (124, 156, 178)
        long_side, short_side = rect.size if horiz else (rect.height, rect.width)

        def point(along, across):
            if horiz:
                return rect.x + along, rect.y + across
            return rect.x + across, rect.y + along

        def part(color, along, across, length_, width, radius):
            size = (length_, width) if horiz else (width, length_)
            pygame.draw.rect(self.screen, color, (point(along, across), size), border_radius=radius)

        tire = 16 if length == 2 else 18
        for along in (14, long_side - 14 - tire):
            for across in (-3, short_side - 3):
                part(tire_color, along, across, tire, 6, 3)

        pygame.draw.rect(self.screen, dark, rect.move(0, 3), border_radius=18)
        pygame.draw.rect(self.screen, base, rect, border_radius=18)
        pygame.draw.rect(self.screen, dark, rect, 2, border_radius=18)

        pad = 24 if length == 2 else 30
        roof_length, roof_width = long_side - pad * 2, short_side - 18
        part(hi, pad, 9, roof_length, roof_width, 12)

        glass = 15 if length == 2 else 18
        front = pad + roof_length - glass - 6
        rear = pad + 6
        part(glass_color, front, 13, glass, roof_width - 8, 5)
        part(glass_color, rear, 15, glass - 2, roof_width - 12, 5)
        pygame.draw.line(self.screen, glass_hi, point(front + 3, 17),
                         point(front + 3, 13 + roof_width - 8 - 4), 2)

        if length >= 3:
            start = rear + glass - 2 + 8
            part(base, start, 14, front - start - 8, roof_width - 10, 6)

        for across in (10, short_side - 22):
            part((255, 246, 182), long_side - 6, across, 4, 12, 2)
        for across in (11, short_side - 21):
            part((184, 34, 30), 2, across, 4, 10, 2)

    def draw_board(self):
        self._card(pygame.Rect(34, 129, 778, 604), fill=MINT, border=MINT_BORDER, radius=28)
        frame = pygame.Rect(BX - 12, BY - 12, N * CELL + 24, N * CELL + 24)
        self._card(frame, fill=SURFACE, border=MINT_BORDER, radius=22)

        for r in range(N):
            for c in range(N):
                cell = pygame.Rect(BX + c * CELL, BY + r * CELL, CELL, CELL)
                pygame.draw.rect(self.screen, GRID_A if (r + c) % 2 == 0 else GRID_B, cell, border_radius=8)
                pygame.draw.rect(self.screen, GRID_LINE, cell, 1, border_radius=8)

        self.draw_exit_sign(self.exit_rect)

        dragged = self.drag["index"] if self.drag else None
        for i in range(len(self.cars)):
            if i != dragged:
                self.draw_car(i)
        if dragged is not None:
            self.draw_car(dragged, self.drag["now"])

    def draw_car(self, index, position=None):
        color, _, _, length, horiz = self.cars[index]
        self.draw_vehicle(self.car_rect(index, position), color, length, horiz)

    def draw_controls(self):
        self._card(pygame.Rect(837, 129, 423, 191), fill=SURFACE, border=BORDER_SOFT, radius=24)
        self.spaced_text("YOUR NEXT CHALLENGE", self.small_font, GREEN, (861, 152), 0.2)
        self.text("Free the red car.", self.heading_font, DARK, (861, 184))

        self._card(pygame.Rect(857, 243, 382, 50), fill=SURFACE_ALT, border=BORDER_SOFT, radius=15)
        for name, rect in self.tabs.items():
            active = name == self.level
            hovered = self.mouse_pos is not None and rect.collidepoint(self.mouse_pos)
            tab_fill = YELLOW if active else (HOVER_GRAY if hovered else None)
            tab_fg = DARK if active else (GREEN if hovered else MUTED)
            self.rounded_button(rect.inflate(-4, -6), name, tab_fill, tab_fg, radius=12)

        self._card(pygame.Rect(837, 338, 423, 102), fill=PALE_YELLOW, border=PALE_YELLOW_BORDER, radius=24)
        self.spaced_text("MOVES", self.small_font, MUTED, (863, 353), 0.2)
        if self.solved:
            subtitle = "Solved!"
        elif self.solve_requested:
            subtitle = "Solver coming soon!"
        elif self.started:
            subtitle = "Playing"
        else:
            subtitle = "Press Start"
        self.text(subtitle, self.button_font, DARK, (863, 386))
        self.text(str(self.moves), self.heading_font, DARK, (1227, 385), "midright")

        self.rounded_button(
            self.start_button,
            "Start",
            self.red_button_color("start", self.start_button),
            WHITE,
            radius=18,
            icon=self.icons.get("play"),
            icon_rect=self.start_icon_rect,
            icon_drawer=None if "play" in self.icons else self._draw_play_icon,
            label_pos=(self.start_icon_rect.right + 12, self.start_button.centery),
            label_anchor="midleft",
        )

        rf, rb = self._secondary_button("reset", self.reset_button)
        self.rounded_button(
            self.reset_button,
            "Reset",
            rf,
            DARK,
            border=rb,
            radius=18,
            icon=self.icons.get("reset"),
            icon_rect=self.reset_icon_rect,
            label_pos=(self.reset_icon_rect.right + 10, self.reset_button.centery),
            label_anchor="midleft",
            gap=10,
        )

        sf, sb = self._secondary_button("solve", self.solve_button)
        self.rounded_button(
            self.solve_button,
            "Solve",
            sf,
            DARK,
            border=sb,
            radius=18,
            icon=self.icons.get("solve"),
            icon_drawer=None if "solve" in self.icons else self._draw_solve_icon,
            icon_rect=self.solve_icon_rect,
            label_pos=(self.solve_icon_rect.right + 10, self.solve_button.centery),
            label_anchor="midleft",
            gap=10,
        )

        hf, hb = self._secondary_button("help", self.help_button, active=self.help_open)
        self.rounded_button(self.help_button, "How to play", hf, DARK, border=hb, radius=16)

    def draw_modal(self):
        overlay = pygame.Surface((W, H), pygame.SRCALPHA)
        overlay.fill((12, 36, 31, 185))
        self.screen.blit(overlay, (0, 0))

        self._card(self.modal, fill=BG, border=BORDER_SOFT, radius=26)

        self.spaced_text("QUICK GUIDE", self.small_font, GREEN, (383, 122), 0.2)
        self.text("How to play", self.heading_font, DARK, (383, 145))
        cf, cb = self._secondary_button("modal_close", self.modal_close)
        self.rounded_button(self.modal_close, fill=cf, border=cb, radius=12, icon_drawer=self._draw_close_icon)

        banner = pygame.Rect(383, 200, 528, 104)
        self._card(banner, fill=MINT, border=MINT_BORDER, radius=18)

        demo_car = pygame.Rect(0, 0, 124, 58)
        arrow_w, gap, exit_w, exit_h = 30, 18, 62, 68
        total_w = demo_car.width + gap + arrow_w + gap + exit_w
        demo_car.midleft = (banner.centerx - total_w // 2, banner.centery)
        self.draw_vehicle(demo_car, "red", 2, True)

        arrow_start = (demo_car.right + gap, banner.centery)
        arrow_tip = (arrow_start[0] + arrow_w, banner.centery)
        self._arrow(arrow_start, arrow_tip, (104, 68, 22))

        mini_exit = pygame.Rect(arrow_tip[0] + gap, banner.centery - exit_h // 2, exit_w, exit_h)
        self.draw_exit_sign(mini_exit, radius=14, text_y=14, arrow_y=45,
                            arrow_left=17, arrow_right=13, head=(8, 7), outlined=False)

        steps = [
            ("1", "Slide along the lane",
             "Drag horizontal cars left or right, and vertical cars up or down.", 326),
            ("2", "Make room",
             "Move blocking cars out of the way so they don't collide or block lanes.", 392),
            ("3", "Reach the exit",
             "Clear the path ahead and slide the red car right to EXIT.", 470),
        ]
        for num, heading, line, y in steps:
            badge = pygame.Rect(383, y, 32, 32)
            pygame.draw.rect(self.screen, MINT, badge, border_radius=10)
            self.text(num, self.button_font, GREEN, badge.center, "center")
            self.text(heading, self.button_font, DARK, (429, y))
            self.text(line, self.body_font, MUTED, (429, y + 27))

        self.rounded_button(
            self.modal_cta,
            "Got it, let's play!",
            self.red_button_color("modal_cta", self.modal_cta),
            WHITE,
            radius=15,
        )

    def draw(self):
        if self.screen_mode == "splash":
            self.draw_splash()
            return
        self.screen.fill(BG)
        self.draw_logo()
        self.draw_board()
        self.draw_controls()
        if self.help_open:
            self.draw_modal()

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

            self.draw()
            self.present()
            clock.tick(60)


if __name__ == "__main__":
    pygame.init()
    Game().run() 

