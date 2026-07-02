import pygame
import sys
import random

# Initialize Pygame
pygame.init()

# Screen settings
WIDTH, HEIGHT = 600, 700
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Tic Tac Toe")

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
NEON_GREEN = (57, 255, 20)
NEON_PINK = (255, 20, 147)
NEON_BLUE = (0, 255, 255)
DARK_BG = (10, 10, 10)

# Fonts
font = pygame.font.SysFont("comicsansms", 40)
large_font = pygame.font.SysFont("comicsansms", 60)

# Game variables
board = ["" for _ in range(9)]
current_player = "X"
game_over = False
winner = None
player_x_name = ""
player_o_name = ""
is_ai_game = False
input_mode = "select_mode"
input_text = ["", ""]
selected_input = 0

# Button areas
mode_buttons = {
    "Player vs Player": pygame.Rect(150, 250, 300, 60),
    "Player vs AI": pygame.Rect(150, 350, 300, 60),
}

clock = pygame.time.Clock()

# Functions
def draw_grid():
    for i in range(1, 3):
        pygame.draw.line(screen, NEON_BLUE, (0, i * 200), (600, i * 200), 5)
        pygame.draw.line(screen, NEON_BLUE, (i * 200, 0), (i * 200, 600), 5)

def draw_board():
    for idx, mark in enumerate(board):
        row, col = idx // 3, idx % 3
        x = col * 200 + 100
        y = row * 200 + 100
        if mark:
            color = NEON_PINK if mark == "X" else NEON_GREEN
            text = font.render(mark, True, color)
            rect = text.get_rect(center=(x, y))
            screen.blit(text, rect)

def check_winner():
    global winner, game_over
    win_combos = [
        (0,1,2), (3,4,5), (6,7,8),
        (0,3,6), (1,4,7), (2,5,8),
        (0,4,8), (2,4,6)
    ]
    for a, b, c in win_combos:
        if board[a] == board[b] == board[c] and board[a] != "":
            winner = board[a]
            game_over = True
            return
    if "" not in board:
        winner = None
        game_over = True

def ai_move():
    empty = [i for i, val in enumerate(board) if val == ""]
    if empty:
        move = random.choice(empty)
        board[move] = "O"
        check_winner()

def draw_end_screen():
    winner_text = "Draw!" if winner is None else f"{player_x_name if winner == 'X' else player_o_name} Wins!"
    text = large_font.render(winner_text, True, NEON_BLUE)
    screen.blit(text, text.get_rect(center=(300, 620)))

    restart_rect = pygame.Rect(150, 640, 130, 40)
    exit_rect = pygame.Rect(320, 640, 130, 40)

    pygame.draw.rect(screen, NEON_PINK, restart_rect)
    pygame.draw.rect(screen, NEON_GREEN, exit_rect)

    restart_text = font.render("Restart", True, BLACK)
    exit_text = font.render("Exit", True, BLACK)

    screen.blit(restart_text, restart_text.get_rect(center=restart_rect.center))
    screen.blit(exit_text, exit_text.get_rect(center=exit_rect.center))

def draw_mode_screen():
    screen.fill(DARK_BG)
    title = large_font.render("Choose Game Mode", True, NEON_BLUE)
    screen.blit(title, title.get_rect(center=(WIDTH//2, 150)))
    for text, rect in mode_buttons.items():
        pygame.draw.rect(screen, NEON_PINK if text == "Player vs Player" else NEON_GREEN, rect)
        label = font.render(text, True, BLACK)
        screen.blit(label, label.get_rect(center=rect.center))

def draw_name_input():
    screen.fill(DARK_BG)
    prompts = ["Enter Player X Name:", "Enter Player O Name:"] if not is_ai_game else ["Enter Your Name:"]
    title = font.render(prompts[selected_input], True, WHITE)
    screen.blit(title, (50, 200))
    input_surface = font.render(input_text[selected_input], True, NEON_BLUE)
    pygame.draw.rect(screen, WHITE, (50, 260, 500, 50), 2)
    input_rect = input_surface.get_rect(midleft=(60, 285))
    screen.blit(input_surface, input_rect)

# Main loop
while True:
    screen.fill(DARK_BG)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        elif input_mode == "select_mode":
            if event.type == pygame.MOUSEBUTTONDOWN:
                if mode_buttons["Player vs Player"].collidepoint(event.pos):
                    is_ai_game = False
                    input_mode = "name_input"
                elif mode_buttons["Player vs AI"].collidepoint(event.pos):
                    is_ai_game = True
                    input_mode = "name_input"
        elif input_mode == "name_input":
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RETURN:
                    if is_ai_game or selected_input == 1:
                        player_x_name = input_text[0] or "Player X"
                        player_o_name = "AI" if is_ai_game else (input_text[1] or "Player O")
                        input_mode = "game"
                    else:
                        selected_input = 1
                elif event.key == pygame.K_BACKSPACE:
                    input_text[selected_input] = input_text[selected_input][:-1]
                else:
                    if len(input_text[selected_input]) < 15:
                        input_text[selected_input] += event.unicode
        elif input_mode == "game" and not game_over:
            if event.type == pygame.MOUSEBUTTONDOWN:
                x, y = event.pos
                if y < 600:
                    row, col = y // 200, x // 200
                    idx = row * 3 + col
                    if board[idx] == "":
                        board[idx] = current_player
                        check_winner()
                        if not game_over:
                            if is_ai_game and current_player == "X":
                                current_player = "O"
                                ai_move()
                                current_player = "X"
                            else:
                                current_player = "O" if current_player == "X" else "X"
        elif game_over:
            if event.type == pygame.MOUSEBUTTONDOWN:
                if pygame.Rect(150, 640, 130, 40).collidepoint(event.pos):
                    board = ["" for _ in range(9)]
                    current_player = "X"
                    game_over = False
                    winner = None
                elif pygame.Rect(320, 640, 130, 40).collidepoint(event.pos):
                    pygame.quit()
                    sys.exit()

    if input_mode == "select_mode":
        draw_mode_screen()
    elif input_mode == "name_input":
        draw_name_input()
    else:
        draw_grid()
        draw_board()
        if game_over:
            draw_end_screen()

    pygame.display.flip()
    clock.tick(60)
