# Modern Red Tic-Tac-Toe — No external sound packages required
# Works on Windows (winsound). If winsound not available, it silently falls back.
import customtkinter as ctk

# Try winsound; if unavailable, provide no-op functions so code never errors.
try:
    import winsound

    def play_click():
        winsound.MessageBeep(winsound.MB_ICONASTERISK)

    def play_win():
        winsound.MessageBeep(winsound.MB_ICONHAND)

    def play_draw():
        winsound.MessageBeep(winsound.MB_OK)

except Exception:
    def play_click(): pass
    def play_win(): pass
    def play_draw(): pass

# Appearance
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("dark-blue")

# Colors
BTN_BG = "#2b2b2b"
ACCENT_RED = "#e74c3c"
ACCENT_RED_LIGHT = "#ff6b61"
WIN_COLOR = "#1abc9c"
DISABLED_BG = "#3a3a3a"

# Game state
current_player = "X"
buttons = []
board = [""] * 9
game_over = False

# Utility: check winner
def check_winner_state():
    wins = [
        (0,1,2),(3,4,5),(6,7,8),
        (0,3,6),(1,4,7),(2,5,8),
        (0,4,8),(2,4,6)
    ]
    for a,b,c in wins:
        if board[a] and board[a] == board[b] == board[c]:
            return (board[a], (a,b,c))
    # draw
    if all(cell != "" for cell in board):
        return ("Draw", None)
    return (None, None)

# Actions
def disable_all():
    for btn in buttons:
        btn.configure(state="disabled", fg_color=DISABLED_BG)

def highlight_win(combo):
    for i in combo:
        buttons[i].configure(fg_color=WIN_COLOR)

def on_cell_click(i):
    global current_player, game_over
    if game_over or board[i] != "":
        return
    play_click()
    board[i] = current_player
    color = ACCENT_RED if current_player == "X" else WIN_COLOR
    buttons[i].configure(text=current_player, fg_color=color)

    winner, combo = check_winner_state()
    if winner == "Draw":
        play_draw()
        result_label.configure(text="🤝 It's a Draw!", text_color="white")
        game_over = True
        disable_all()
        return
    elif winner:
        play_win()
        result_label.configure(text=f"🏆 Player {winner} wins!", text_color="yellow")
        highlight_win(combo)
        game_over = True
        disable_all()
        return

    # swap player
    current_player = "O" if current_player == "X" else "X"
    result_label.configure(text=f"Player {current_player}'s turn", text_color="white")

def restart_game():
    global current_player, board, game_over
    play_click()
    current_player = "X"
    board = [""] * 9
    game_over = False
    result_label.configure(text="Player X ", text_color="white")
    for btn in buttons:
        btn.configure(text="", state="normal", fg_color=BTN_BG)

# Hover glow handlers
def on_enter(i):
    if not game_over and board[i] == "":
        try:
            buttons[i].configure(fg_color=ACCENT_RED_LIGHT)
        except: pass

def on_leave(i):
    if not game_over and board[i] == "":
        try:
            buttons[i].configure(fg_color=BTN_BG)
        except: pass

# Build UI
app = ctk.CTk()
app.title("Tic Tac Toe — Red Theme")
app.geometry("420x540")
app.resizable(False, False)

title = ctk.CTkLabel(app, text="🔥 TIC TAC TOE", font=("Arial", 22, "bold"), text_color="red")
title.pack(pady=(14,6))

result_label = ctk.CTkLabel(app, text="Player X's turn", font=("Arial", 14, "bold"))
result_label.pack(pady=(0,10))

board_frame = ctk.CTkFrame(app, fg_color="#151515", corner_radius=14)
board_frame.pack(padx=16, pady=8)

# Create 3x3 grid of buttons
for i in range(9):
    btn = ctk.CTkButton(
        board_frame,
        text="",
        width=110,
        height=110,
        fg_color=BTN_BG,
        hover_color=ACCENT_RED_LIGHT,
        corner_radius=12,
        font=("Arial", 36, "bold"),
        command=lambda idx=i: on_cell_click(idx)
    )
    btn.grid(row=i//3, column=i%3, padx=14, pady=6)
    # bind hover for glow (works even with CustomTkinter buttons)
    btn.bind("<Enter>", lambda e, idx=i: on_enter(idx))
    btn.bind("<Leave>", lambda e, idx=i: on_leave(idx))
    buttons.append(btn)

# Controls
controls = ctk.CTkFrame(app, fg_color="#101010", corner_radius=10)
controls.pack(padx=8, pady=8, fill="x")

restart_btn = ctk.CTkButton(
    controls,
    text="🔁 Restart",
    fg_color=ACCENT_RED,
    hover_color=ACCENT_RED_LIGHT,
    font=("Arial", 14, "bold"),
    corner_radius=10,
    command=restart_game
)
restart_btn.pack(side="left", expand=True, fill="x", padx=14, pady=6)

quit_btn = ctk.CTkButton(
    controls,
    text="⏻ Quit",
    fg_color="#5a5a5a",
    hover_color="#7a7a7a",
    font=("Arial", 14, "bold"),
    corner_radius=10,
    command=lambda: (play_click(), app.destroy())
)
quit_btn.pack(side="right", expand=True, fill="x", padx=14, pady=6)

# Start
app.mainloop()
