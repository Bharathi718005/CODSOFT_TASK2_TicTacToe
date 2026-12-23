import tkinter as tk

# -----------------------------
# Colour Theme
# -----------------------------

BG = "#0F172A"
CARD = "#1E293B"
CELL = "#334155"
HOVER = "#475569"

BLUE = "#38BDF8"
PINK = "#F472B6"
PURPLE = "#8B5CF6"
WHITE = "#F8FAFC"
GRAY = "#94A3B8"
GREEN = "#22C55E"

# -----------------------------
# Game Variables
# -----------------------------

board = [""] * 9

human_score = 0
ai_score = 0
draw_score = 0

game_over = False
ai_thinking = False
ai_job = None

buttons = []

# Winning combinations
winning_combinations = [
    (0, 1, 2),
    (3, 4, 5),
    (6, 7, 8),
    (0, 3, 6),
    (1, 4, 7),
    (2, 5, 8),
    (0, 4, 8),
    (2, 4, 6)
]

# -----------------------------
# Check Winner
# -----------------------------

def check_winner(b, player):

    for a, c, d in winning_combinations:

        if b[a] == b[c] == b[d] == player:
            return True

    return False


# -----------------------------
# Find Winning Squares
# -----------------------------

def winning_squares(player):

    for a, b, c in winning_combinations:

        if board[a] == board[b] == board[c] == player:
            return (a, b, c)

    return ()


# -----------------------------
# Minimax AI Algorithm
# -----------------------------

def minimax(b, is_maximizing, depth):

    if check_winner(b, "O"):
        return 10 - depth

    if check_winner(b, "X"):
        return depth - 10

    if "" not in b:
        return 0

    if is_maximizing:

        best_score = -100

        for i in range(9):

            if b[i] == "":

                b[i] = "O"

                score = minimax(b, False, depth + 1)

                b[i] = ""

                best_score = max(best_score, score)

        return best_score

    else:

        best_score = 100

        for i in range(9):

            if b[i] == "":

                b[i] = "X"

                score = minimax(b, True, depth + 1)

                b[i] = ""

                best_score = min(best_score, score)

        return best_score


# -----------------------------
# Find Best AI Move
# -----------------------------

def best_move():

    best_score = -100
    move = -1

    for i in range(9):

        if board[i] == "":

            board[i] = "O"

            score = minimax(board, False, 0)

            board[i] = ""

            if score > best_score:

                best_score = score
                move = i

    return move


# -----------------------------
# Update Scoreboard
# -----------------------------

def update_scores():

    human_label.config(text=str(human_score))
    ai_label.config(text=str(ai_score))
    draw_label.config(text=str(draw_score))


# -----------------------------
# Check Game Result
# -----------------------------

def check_game():

    global game_over
    global human_score, ai_score, draw_score

    if check_winner(board, "X"):

        human_score += 1
        game_over = True

        status_label.config(
            text="YOU WIN!",
            fg=BLUE
        )

        highlight_winner("X", BLUE)

    elif check_winner(board, "O"):

        ai_score += 1
        game_over = True

        status_label.config(
            text="AI WINS!",
            fg=PINK
        )

        highlight_winner("O", PINK)

    elif "" not in board:

        draw_score += 1
        game_over = True

        status_label.config(
            text="GAME DRAW!",
            fg=GRAY
        )

    update_scores()

    return game_over


# -----------------------------
# Highlight Winning Squares
# -----------------------------

def highlight_winner(player, colour):

    for i in winning_squares(player):

        buttons[i].config(
            bg=colour,
            fg=BG,
            activebackground=colour,
            activeforeground=BG
        )


# -----------------------------
# AI Turn
# -----------------------------

def ai_turn():

    global ai_thinking, ai_job

    ai_job = None

    if game_over:
        return

    move = best_move()

    if move != -1:

        board[move] = "O"

        buttons[move].config(
            text="O",
            fg=PINK,
            activeforeground=PINK
        )

    ai_thinking = False

    if not check_game():

        status_label.config(
            text="Your Turn",
            fg=BLUE
        )


# -----------------------------
# Human Player Turn
# -----------------------------

def player_move(i):

    global ai_thinking, ai_job

    if board[i] != "" or game_over or ai_thinking:
        return

    board[i] = "X"

    buttons[i].config(
        text="X",
        fg=BLUE,
        activeforeground=BLUE
    )

    if not check_game():

        ai_thinking = True

        status_label.config(
            text="AI is thinking...",
            fg=PINK
        )

        ai_job = window.after(400, ai_turn)


# -----------------------------
# Restart Game
# -----------------------------

def restart_game():

    global board, game_over
    global ai_thinking, ai_job

    if ai_job is not None:

        window.after_cancel(ai_job)
        ai_job = None

    board = [""] * 9

    game_over = False
    ai_thinking = False

    for button in buttons:

        button.config(
            text="",
            bg=CELL,
            fg=WHITE,
            activebackground=HOVER,
            activeforeground=WHITE
        )

    status_label.config(
        text="Your Turn",
        fg=BLUE
    )


# -----------------------------
# Reset All Scores
# -----------------------------

def reset_scores():

    global human_score, ai_score, draw_score

    human_score = 0
    ai_score = 0
    draw_score = 0

    update_scores()
    restart_game()


# -----------------------------
# Hover Effect
# -----------------------------

def on_enter(i):

    if board[i] == "" and not game_over:
        buttons[i].config(bg=HOVER)


def on_leave(i):

    if board[i] == "" and not game_over:
        buttons[i].config(bg=CELL)


# -----------------------------
# Main Window
# -----------------------------

window = tk.Tk()

window.title("Neon Tic-Tac-Toe | AI Game")

window.geometry("520x720")
window.resizable(False, False)

window.configure(bg=BG)


# -----------------------------
# Main Heading
# -----------------------------

heading = tk.Label(
    window,
    text="TIC-TAC-TOE",
    font=("Segoe UI", 30, "bold"),
    bg=BG,
    fg=BLUE
)

heading.pack(pady=(20, 0))


subtitle = tk.Label(
    window,
    text="AI CHALLENGE  |  HUMAN VS COMPUTER",
    font=("Segoe UI", 10, "bold"),
    bg=BG,
    fg=GRAY
)

subtitle.pack(pady=(0, 15))


# Decorative line
line = tk.Frame(
    window,
    bg=PURPLE,
    height=3
)

line.pack(fill="x", padx=40, pady=5)


# -----------------------------
# Scoreboard
# -----------------------------

score_frame = tk.Frame(
    window,
    bg=BG
)

score_frame.pack(pady=15)


def create_score_card(parent, name, colour):

    frame = tk.Frame(
        parent,
        bg=CARD,
        width=140,
        height=75
    )

    frame.pack(side="left", padx=5)
    frame.pack_propagate(False)

    label = tk.Label(
        frame,
        text=name,
        font=("Segoe UI", 11, "bold"),
        bg=CARD,
        fg=colour
    )

    label.pack(pady=(5, 0))

    value = tk.Label(
        frame,
        text="0",
        font=("Segoe UI", 20, "bold"),
        bg=CARD,
        fg=WHITE
    )

    value.pack()

    return value


human_label = create_score_card(
    score_frame, "YOU (X)", BLUE
)

ai_label = create_score_card(
    score_frame, "AI (O)", PINK
)

draw_label = create_score_card(
    score_frame, "DRAWS", GRAY
)


# -----------------------------
# Game Status
# -----------------------------

status_label = tk.Label(
    window,
    text="Your Turn",
    font=("Segoe UI", 17, "bold"),
    bg=BG,
    fg=BLUE
)

status_label.pack(pady=5)


# -----------------------------
# Game Board
# -----------------------------

board_frame = tk.Frame(
    window,
    bg=BG
)

board_frame.pack(pady=10)


for i in range(9):

    button = tk.Button(
        board_frame,
        text="",
        font=("Segoe UI", 36, "bold"),
        width=3,
        height=1,
        bg=CELL,
        fg=WHITE,
        activebackground=HOVER,
        activeforeground=WHITE,
        relief="flat",
        borderwidth=0,
        cursor="hand2",
        command=lambda i=i: player_move(i)
    )

    button.grid(
        row=i // 3,
        column=i % 3,
        padx=6,
        pady=6,
        ipadx=12,
        ipady=8
    )

    button.bind(
        "<Enter>",
        lambda event, i=i: on_enter(i)
    )

    button.bind(
        "<Leave>",
        lambda event, i=i: on_leave(i)
    )

    buttons.append(button)


# -----------------------------
# Control Buttons
# -----------------------------

control_frame = tk.Frame(
    window,
    bg=BG
)

control_frame.pack(pady=15)


restart_button = tk.Button(
    control_frame,
    text="New Game",
    font=("Segoe UI", 12, "bold"),
    bg=PURPLE,
    fg=WHITE,
    activebackground="#7C3AED",
    activeforeground=WHITE,
    relief="flat",
    cursor="hand2",
    padx=20,
    pady=10,
    command=restart_game
)

restart_button.pack(side="left", padx=8)


reset_button = tk.Button(
    control_frame,
    text="Reset Scores",
    font=("Segoe UI", 12, "bold"),
    bg=CARD,
    fg=WHITE,
    activebackground=HOVER,
    activeforeground=WHITE,
    relief="flat",
    cursor="hand2",
    padx=15,
    pady=10,
    command=reset_scores
)

reset_button.pack(side="left", padx=8)


# -----------------------------
# Footer
# -----------------------------

footer = tk.Label(
    window,
    text="Powered by Minimax AI",
    font=("Segoe UI", 10, "italic"),
    bg=BG,
    fg=GRAY
)

footer.pack(pady=5)


# -----------------------------
# Start Game
# -----------------------------

window.mainloop()