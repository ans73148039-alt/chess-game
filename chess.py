"""
Chess Game - Python Terminal
Two players, same computer
"""

def create_board():
    board = [['.' for _ in range(8)] for _ in range(8)]
    
    # Black pieces (uppercase)
    board[0] = ['R','N','B','Q','K','B','N','R']
    board[1] = ['P','P','P','P','P','P','P','P']
    
    # White pieces (lowercase)
    board[6] = ['p','p','p','p','p','p','p','p']
    board[7] = ['r','n','b','q','k','b','n','r']
    
    return board


def print_board(board):
    symbols = {
        'R': '♜', 'N': '♞', 'B': '♝', 'Q': '♛', 'K': '♚', 'P': '♟',
        'r': '♖', 'n': '♘', 'b': '♗', 'q': '♕', 'k': '♔', 'p': '♙',
        '.': '·'
    }
    print("\n    a  b  c  d  e  f  g  h")
    print("   " + "-" * 25)
    for i, row in enumerate(board):
        row_str = f" {8-i} | "
        for cell in row:
            row_str += symbols.get(cell, cell) + "  "
        print(row_str + f"| {8-i}")
    print("   " + "-" * 25)
    print("    a  b  c  d  e  f  g  h\n")


def parse_pos(pos):
    """'e2' ko (row, col) mein convert karo"""
    try:
        col = ord(pos[0]) - ord('a')
        row = 8 - int(pos[1])
        if 0 <= row <= 7 and 0 <= col <= 7:
            return row, col
    except:
        pass
    return None


def is_white(piece):
    return piece.islower() and piece != '.'

def is_black(piece):
    return piece.isupper() and piece != '.'

def is_empty(piece):
    return piece == '.'

def same_team(p1, p2):
    return (is_white(p1) and is_white(p2)) or (is_black(p1) and is_black(p2))


def get_pawn_moves(board, r, c, piece):
    moves = []
    white = is_white(piece)
    direction = -1 if white else 1
    start_row = 6 if white else 1

    # Aage badhna
    nr = r + direction
    if 0 <= nr <= 7 and is_empty(board[nr][c]):
        moves.append((nr, c))
        # Pehli chaal mein 2 ghar
        if r == start_row and is_empty(board[r + 2*direction][c]):
            moves.append((r + 2*direction, c))

    # Diagonal attack
    for dc in [-1, 1]:
        nc = c + dc
        if 0 <= nr <= 7 and 0 <= nc <= 7:
            target = board[nr][nc]
            if (white and is_black(target)) or (not white and is_white(target)):
                moves.append((nr, nc))
    return moves


def get_rook_moves(board, r, c, piece):
    moves = []
    for dr, dc in [(-1,0),(1,0),(0,-1),(0,1)]:
        nr, nc = r+dr, c+dc
        while 0 <= nr <= 7 and 0 <= nc <= 7:
            target = board[nr][nc]
            if is_empty(target):
                moves.append((nr, nc))
            elif not same_team(piece, target):
                moves.append((nr, nc))
                break
            else:
                break
            nr += dr
            nc += dc
    return moves


def get_bishop_moves(board, r, c, piece):
    moves = []
    for dr, dc in [(-1,-1),(-1,1),(1,-1),(1,1)]:
        nr, nc = r+dr, c+dc
        while 0 <= nr <= 7 and 0 <= nc <= 7:
            target = board[nr][nc]
            if is_empty(target):
                moves.append((nr, nc))
            elif not same_team(piece, target):
                moves.append((nr, nc))
                break
            else:
                break
            nr += dr
            nc += dc
    return moves


def get_knight_moves(board, r, c, piece):
    moves = []
    for dr, dc in [(-2,-1),(-2,1),(2,-1),(2,1),(-1,-2),(-1,2),(1,-2),(1,2)]:
        nr, nc = r+dr, c+dc
        if 0 <= nr <= 7 and 0 <= nc <= 7:
            if not same_team(piece, board[nr][nc]):
                moves.append((nr, nc))
    return moves


def get_queen_moves(board, r, c, piece):
    return get_rook_moves(board, r, c, piece) + get_bishop_moves(board, r, c, piece)


def get_king_moves(board, r, c, piece):
    moves = []
    for dr in [-1, 0, 1]:
        for dc in [-1, 0, 1]:
            if dr == 0 and dc == 0:
                continue
            nr, nc = r+dr, c+dc
            if 0 <= nr <= 7 and 0 <= nc <= 7:
                if not same_team(piece, board[nr][nc]):
                    moves.append((nr, nc))
    return moves


def get_valid_moves(board, r, c):
    piece = board[r][c]
    p = piece.lower()
    if p == 'p': return get_pawn_moves(board, r, c, piece)
    if p == 'r': return get_rook_moves(board, r, c, piece)
    if p == 'b': return get_bishop_moves(board, r, c, piece)
    if p == 'n': return get_knight_moves(board, r, c, piece)
    if p == 'q': return get_queen_moves(board, r, c, piece)
    if p == 'k': return get_king_moves(board, r, c, piece)
    return []


def find_king(board, white_turn):
    king = 'k' if white_turn else 'K'
    for r in range(8):
        for c in range(8):
            if board[r][c] == king:
                return r, c
    return None


def is_in_check(board, white_turn):
    king_pos = find_king(board, white_turn)
    if not king_pos:
        return False
    kr, kc = king_pos
    opponent_white = not white_turn
    for r in range(8):
        for c in range(8):
            piece = board[r][c]
            if (opponent_white and is_white(piece)) or (not opponent_white and is_black(piece)):
                if king_pos in get_valid_moves(board, r, c):
                    return True
    return False


def make_move(board, fr, fc, tr, tc):
    import copy
    new_board = copy.deepcopy(board)
    piece = new_board[fr][fc]
    new_board[tr][tc] = piece
    new_board[fr][fc] = '.'

    # Pawn promotion
    if piece == 'p' and tr == 0:
        new_board[tr][tc] = 'q'
    if piece == 'P' and tr == 7:
        new_board[tr][tc] = 'Q'

    return new_board


def has_any_legal_move(board, white_turn):
    for r in range(8):
        for c in range(8):
            piece = board[r][c]
            if (white_turn and is_white(piece)) or (not white_turn and is_black(piece)):
                for (tr, tc) in get_valid_moves(board, r, c):
                    new_board = make_move(board, r, c, tr, tc)
                    if not is_in_check(new_board, white_turn):
                        return True
    return False


def get_move_input(board, white_turn):
    player = "White (lowercase)" if white_turn else "Black (UPPERCASE)"
    while True:
        try:
            inp = input(f"  {player} ki chaal (e.g. e2 e4) ya 'quit': ").strip().lower()
            if inp == 'quit':
                return None, None, None, None
            parts = inp.split()
            if len(parts) != 2:
                print("  ❌ Do positions likhein, jaise: e2 e4")
                continue
            from_pos = parse_pos(parts[0])
            to_pos = parse_pos(parts[1])
            if not from_pos or not to_pos:
                print("  ❌ Galat position. a-h aur 1-8 use karein.")
                continue
            fr, fc = from_pos
            tr, tc = to_pos
            piece = board[fr][fc]
            if is_empty(piece):
                print("  ❌ Is ghar mein koi mohra nahi.")
                continue
            if white_turn and not is_white(piece):
                print("  ❌ Yeh White ka mohra nahi hai.")
                continue
            if not white_turn and not is_black(piece):
                print("  ❌ Yeh Black ka mohra nahi hai.")
                continue
            valid = get_valid_moves(board, fr, fc)
            if (tr, tc) not in valid:
                print("  ❌ Yeh chaal is mohrе ke liye valid nahi.")
                continue
            # Check agar apna raja check mein aata hai
            new_board = make_move(board, fr, fc, tr, tc)
            if is_in_check(new_board, white_turn):
                print("  ❌ Is chaal se tumhara Raja check mein aa jaega!")
                continue
            return fr, fc, tr, tc
        except KeyboardInterrupt:
            return None, None, None, None


def play_game():
    print("\n" + "=" * 40)
    print("        ♔ CHESS GAME - PYTHON ♚")
    print("=" * 40)
    print("  White = lowercase (p,r,n,b,q,k)")
    print("  Black = UPPERCASE (P,R,N,B,Q,K)")
    print("  Chaal likhne ka tarika: e2 e4")
    print("  Bahar nikalna: quit")
    print("=" * 40)

    board = create_board()
    white_turn = True
    move_count = 1

    while True:
        print_board(board)

        if is_in_check(board, white_turn):
            player = "White" if white_turn else "Black"
            print(f"  ⚠️  {player} CHECK mein hai!\n")

        if not has_any_legal_move(board, white_turn):
            if is_in_check(board, white_turn):
                winner = "Black" if white_turn else "White"
                print(f"  ♟️  CHECKMATE! {winner} jeet gaya! 🎉\n")
            else:
                print("  🤝 STALEMATE! Draw ho gaya.\n")
            break

        turn_label = "White" if white_turn else "Black"
        print(f"  Chaal #{move_count} — {turn_label} ki baari")

        fr, fc, tr, tc = get_move_input(board, white_turn)

        if fr is None:
            print("\n  Game chhod di gayi. Phir milenge! 👋\n")
            break

        board = make_move(board, fr, fc, tr, tc)

        if not white_turn:
            move_count += 1
        white_turn = not white_turn


def main():
    while True:
        play_game()
        again = input("  Dobara khelna hai? (h/n): ").strip().lower()
        if again != 'h':
            print("\n  Shukriya khelne ka! ♔\n")
            break


if __name__ == "__main__":
    main()
