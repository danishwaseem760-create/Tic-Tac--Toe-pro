"""
TIC TAC TOE PRO - GUI EDITION
Mouse + touch friendly graphical game using Pygame.

Install:
    python -m pip install pygame

Run:
    python tic_tac_toe_pro_gui.py
"""

import sys
import random
import pygame

pygame.init()

WIDTH, HEIGHT = 520, 680
SCREEN = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Tic Tac Toe Pro")
CLOCK = pygame.time.Clock()

BG = (15, 20, 38)
PANEL = (26, 34, 58)
CELL = (37, 48, 78)
CELL_HOVER = (49, 65, 101)
WHITE = (242, 246, 255)
MUTED = (160, 174, 204)
BLUE = (75, 160, 255)
PINK = (255, 105, 160)
GREEN = (80, 220, 160)
GOLD = (255, 205, 90)

TITLE = pygame.font.SysFont("arial", 34, bold=True)
SUBTITLE = pygame.font.SysFont("arial", 17)
FONT = pygame.font.SysFont("arial", 25, bold=True)
SMALL = pygame.font.SysFont("arial", 18)
MARK = pygame.font.SysFont("arial", 66, bold=True)

board = [""] * 9
scores = {"X": 0, "O": 0, "Draw": 0}
mode = None
current = "X"
game_state = "menu"   # menu, playing, result
message = "Choose a game mode"
round_over = False

WIN_LINES = [
    (0, 1, 2), (3, 4, 5), (6, 7, 8),
    (0, 3, 6), (1, 4, 7), (2, 5, 8),
    (0, 4, 8), (2, 4, 6)
]

def text_center(surface, text, font, color, center):
    image = font.render(text, True, color)
    surface.blit(image, image.get_rect(center=center))

def draw_button(rect, label, hover=False, color=BLUE):
    pygame.draw.rect(SCREEN, CELL_HOVER if hover else PANEL, rect, border_radius=14)
    pygame.draw.rect(SCREEN, color, rect, width=2, border_radius=14)
    text_center(SCREEN, label, FONT, WHITE, rect.center)

def winner(state):
    for a, b, c in WIN_LINES:
        if state[a] and state[a] == state[b] == state[c]:
            return state[a]
    return None

def moves(state):
    return [i for i, value in enumerate(state) if not value]

def minimax(state, maximizing):
    result = winner(state)
    if result == "O":
        return 10
    if result == "X":
        return -10
    if not moves(state):
        return 0
    if maximizing:
        best = -100
        for i in moves(state):
            state[i] = "O"
            best = max(best, minimax(state, False))
            state[i] = ""
        return best
    best = 100
    for i in moves(state):
        state[i] = "X"
        best = min(best, minimax(state, True))
        state[i] = ""
    return best

def ai_move():
    best_score = -100
    choices = []
    for i in moves(board):
        board[i] = "O"
        score = minimax(board, False)
        board[i] = ""
        if score > best_score:
            best_score, choices = score, [i]
        elif score == best_score:
            choices.append(i)
    return random.choice(choices) if choices else None

def start_game(selected_mode):
    global board, mode, current, game_state, message, round_over
    board = [""] * 9
    mode = selected_mode
    current = "X"
    game_state = "playing"
    message = "Your turn — X"
    round_over = False

def finish_round():
    global game_state, message, round_over
    result = winner(board)
    if result:
        scores[result] += 1
        message = f"{result} wins!"
    elif not moves(board):
        scores["Draw"] += 1
        message = "It's a draw!"
    else:
        return
    game_state = "result"
    round_over = True

def play_at(index):
    global current, message
    if game_state != "playing" or board[index]:
        return
    board[index] = current
    finish_round()
    if game_state != "playing":
        return
    if mode == "ai":
        current = "O"
        message = "Computer is thinking..."
        pygame.display.flip()
        pygame.time.delay(250)
        choice = ai_move()
        if choice is not None:
            board[choice] = "O"
        finish_round()
        if game_state == "playing":
            current = "X"
            message = "Your turn — X"
    else:
        current = "O" if current == "X" else "X"
        message = f"Player {current}'s turn"

def draw():
    SCREEN.fill(BG)
    text_center(SCREEN, "TIC TAC TOE PRO", TITLE, WHITE, (WIDTH // 2, 48))
    text_center(SCREEN, "GRAPHICAL EDITION", SUBTITLE, MUTED, (WIDTH // 2, 80))

    # Score panel
    pygame.draw.rect(SCREEN, PANEL, (35, 108, 450, 64), border_radius=14)
    text_center(SCREEN, f"X: {scores['X']}", SMALL, BLUE, (105, 140))
    text_center(SCREEN, f"O: {scores['O']}", SMALL, PINK, (260, 140))
    text_center(SCREEN, f"Draw: {scores['Draw']}", SMALL, GREEN, (410, 140))

    if game_state == "menu":
        text_center(SCREEN, "SELECT GAME MODE", FONT, WHITE, (WIDTH // 2, 260))
        mx, my = pygame.mouse.get_pos()
        b1 = pygame.Rect(85, 315, 350, 62)
        b2 = pygame.Rect(85, 400, 350, 62)
        draw_button(b1, "PLAYER  vs  PLAYER", b1.collidepoint(mx, my), BLUE)
        draw_button(b2, "PLAYER  vs  SMART AI", b2.collidepoint(mx, my), PINK)
        text_center(SCREEN, "Tap or click a mode to begin", SMALL, MUTED, (WIDTH // 2, 510))
    else:
        text_center(SCREEN, message, FONT, GOLD if game_state == "result" else WHITE,
                    (WIDTH // 2, 205))
        grid_x, grid_y, size, gap = 65, 245, 122, 12
        mx, my = pygame.mouse.get_pos()
        for i in range(9):
            row, col = divmod(i, 3)
            rect = pygame.Rect(grid_x + col * (size + gap),
                               grid_y + row * (size + gap), size, size)
            hover = rect.collidepoint(mx, my) and game_state == "playing"
            pygame.draw.rect(SCREEN, CELL_HOVER if hover else CELL, rect, border_radius=16)
            pygame.draw.rect(SCREEN, (65, 82, 120), rect, width=2, border_radius=16)
            mark = board[i]
            if mark:
                text_center(SCREEN, mark, MARK, BLUE if mark == "X" else PINK, rect.center)
            else:
                text_center(SCREEN, str(i + 1), SMALL, MUTED, rect.center)

        mx, my = pygame.mouse.get_pos()
        new_rect = pygame.Rect(55, 655-62, 195, 48)
        menu_rect = pygame.Rect(270, 655-62, 195, 48)
        draw_button(new_rect, "PLAY AGAIN", new_rect.collidepoint(mx, my), GREEN)
        draw_button(menu_rect, "MAIN MENU", menu_rect.collidepoint(mx, my), BLUE)

    pygame.display.flip()

def main():
    global game_state
    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                pos = event.pos
                if game_state == "menu":
                    if pygame.Rect(85, 315, 350, 62).collidepoint(pos):
                        start_game("pvp")
                    elif pygame.Rect(85, 400, 350, 62).collidepoint(pos):
                        start_game("ai")
                else:
                    new_rect = pygame.Rect(55, 593, 195, 48)
                    menu_rect = pygame.Rect(270, 593, 195, 48)
                    if new_rect.collidepoint(pos):
                        start_game(mode)
                    elif menu_rect.collidepoint(pos):
                        game_state = "menu"
                    elif game_state == "playing":
                        gx, gy, size, gap = 65, 245, 122, 12
                        for i in range(9):
                            row, col = divmod(i, 3)
                            rect = pygame.Rect(gx + col*(size+gap), gy + row*(size+gap), size, size)
                            if rect.collidepoint(pos):
                                play_at(i)
                                break
        draw()
        CLOCK.tick(60)
    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()
