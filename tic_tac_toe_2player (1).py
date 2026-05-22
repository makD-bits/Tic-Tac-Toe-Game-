# ============================================
#   TIC TAC TOE GAME (2 Players)
#   Player X vs Player O
#   Built with Tkinter
# ============================================

import tkinter as tk

# ---------- GAME DATA ----------
# board is a list of 9 spaces representing the 3x3 grid
# Positions:
#   0 | 1 | 2
#   3 | 4 | 5
#   6 | 7 | 8

board = [" "] * 9               # the game board (9 empty spaces)
buttons = []                    # stores the 9 button widgets
current_player = "X"            # X always starts
game_over = False               # True when round ends
scores = {"X": 0, "O": 0, "Draws": 0}

# Colors (matching the modern design)
COLOR_BG = "#FFFFFF"
COLOR_CELL = "#F5F5F5"
COLOR_X = "#185FA5"             # blue
COLOR_O = "#3B6D11"             # green
COLOR_WIN = "#D0E8FF"           # light blue highlight
COLOR_TEXT = "#333333"


# ---------- FUNCTION 1: Check if someone won ----------
def check_winner(symbol):
    # All 8 winning lines (3 rows, 3 columns, 2 diagonals)
    win_patterns = [
        [0, 1, 2], [3, 4, 5], [6, 7, 8],   # rows
        [0, 3, 6], [1, 4, 7], [2, 5, 8],   # columns
        [0, 4, 8], [2, 4, 6]               # diagonals
    ]
    for pattern in win_patterns:
        if board[pattern[0]] == symbol and \
           board[pattern[1]] == symbol and \
           board[pattern[2]] == symbol:
            return pattern
    return None


# ---------- FUNCTION 2: Check if board is full ----------
def is_board_full():
    return " " not in board


# ---------- FUNCTION 3: Handle button click ----------
def cell_click(index):
    global current_player, game_over

    # Ignore click if game over or cell already taken
    if game_over or board[index] != " ":
        return

    # Place the current player's symbol
    board[index] = current_player
    color = COLOR_X if current_player == "X" else COLOR_O
    buttons[index].config(text=current_player, fg=color)

    # Check if current player won
    win_line = check_winner(current_player)
    if win_line:
        highlight_winner(win_line)
        scores[current_player] += 1
        update_scoreboard()
        status_label.config(text=f"Player {current_player} wins! 🎉", fg=color)
        game_over = True
        return

    # Check for a draw
    if is_board_full():
        scores["Draws"] += 1
        update_scoreboard()
        status_label.config(text="It's a draw!", fg=COLOR_TEXT)
        game_over = True
        return

    # Switch to other player
    current_player = "O" if current_player == "X" else "X"
    next_color = COLOR_X if current_player == "X" else COLOR_O
    status_label.config(text=f"Player {current_player}'s turn", fg=next_color)


# ---------- FUNCTION 4: Highlight winning line ----------
def highlight_winner(line):
    for i in line:
        buttons[i].config(bg=COLOR_WIN)


# ---------- FUNCTION 5: Reset board for new round ----------
def reset_game():
    global board, current_player, game_over
    board = [" "] * 9
    current_player = "X"
    game_over = False
    for btn in buttons:
        btn.config(text=" ", bg=COLOR_CELL)
    status_label.config(text="Player X's turn", fg=COLOR_X)


# ---------- FUNCTION 6: Update scoreboard labels ----------
def update_scoreboard():
    x_score_label.config(text=str(scores["X"]))
    o_score_label.config(text=str(scores["O"]))
    draws_label.config(text=str(scores["Draws"]))


# ============================================
#   BUILDING THE WINDOW (UI)
# ============================================

window = tk.Tk()
window.title("Tic Tac Toe")
window.config(bg=COLOR_BG, padx=30, pady=30)
window.resizable(False, False)


# --- Scoreboard at the top ---
score_frame = tk.Frame(window, bg=COLOR_BG)
score_frame.pack(pady=(0, 15))

# Player X score card
x_card = tk.Frame(score_frame, bg=COLOR_CELL, padx=20, pady=8)
x_card.grid(row=0, column=0, padx=5)
tk.Label(x_card, text="Player X", font=("Helvetica", 10),
         bg=COLOR_CELL, fg="#666666").pack()
x_score_label = tk.Label(x_card, text="0", font=("Helvetica", 18, "bold"),
                         bg=COLOR_CELL, fg=COLOR_X)
x_score_label.pack()

# Draws score card
d_card = tk.Frame(score_frame, bg=COLOR_CELL, padx=20, pady=8)
d_card.grid(row=0, column=1, padx=5)
tk.Label(d_card, text="Draws", font=("Helvetica", 10),
         bg=COLOR_CELL, fg="#666666").pack()
draws_label = tk.Label(d_card, text="0", font=("Helvetica", 18, "bold"),
                       bg=COLOR_CELL, fg="#888888")
draws_label.pack()

# Player O score card
o_card = tk.Frame(score_frame, bg=COLOR_CELL, padx=20, pady=8)
o_card.grid(row=0, column=2, padx=5)
tk.Label(o_card, text="Player O", font=("Helvetica", 10),
         bg=COLOR_CELL, fg="#666666").pack()
o_score_label = tk.Label(o_card, text="0", font=("Helvetica", 18, "bold"),
                         bg=COLOR_CELL, fg=COLOR_O)
o_score_label.pack()


# --- Status (whose turn it is) ---
status_label = tk.Label(window, text="Player X's turn",
                        font=("Helvetica", 14, "bold"),
                        bg=COLOR_BG, fg=COLOR_X)
status_label.pack(pady=(0, 15))


# --- Game board (3x3 grid of buttons) ---
board_frame = tk.Frame(window, bg=COLOR_BG)
board_frame.pack()

for i in range(9):
    btn = tk.Button(board_frame, text=" ",
                    font=("Helvetica", 28, "bold"),
                    width=4, height=2,
                    bg=COLOR_CELL, fg=COLOR_TEXT,
                    activebackground="#E0E0E0",
                    relief="flat", borderwidth=0,
                    command=lambda idx=i: cell_click(idx))
    btn.grid(row=i // 3, column=i % 3, padx=4, pady=4)
    buttons.append(btn)


# --- New Game button ---
new_game_btn = tk.Button(window, text="New Game",
                         font=("Helvetica", 11),
                         bg=COLOR_BG, fg=COLOR_TEXT,
                         activebackground="#EEEEEE",
                         relief="solid", borderwidth=2,
                         padx=20, pady=6,
                         command=reset_game)
new_game_btn.pack(pady=(20, 0))


# ---------- Start the game ----------
window.mainloop()
