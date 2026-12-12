import pygame
import chess

# Initialize pygame
pygame.init()

# Constants
SCREEN_WIDTH, SCREEN_HEIGHT = 900, 900
SQUARE_SIZE = SCREEN_WIDTH // 8
WHITE = (255, 255, 255)
LIGHT_BROWN = (210, 180, 140)
LIGHT_GRAY = (200, 200, 200)
RED = (255, 0, 0)
GREEN = (0, 255, 0, 128)

# Initialize the chess board
board = chess.Board()

# Load images for chess pieces
piece_images = {
    (chess.PAWN, chess.WHITE): pygame.image.load("White_Pawn.png"),
    (chess.ROOK, chess.WHITE): pygame.image.load("White_Rook.png"),
    (chess.KNIGHT, chess.WHITE): pygame.image.load("White_Knight.png"),
    (chess.BISHOP, chess.WHITE): pygame.image.load("White_Bishop.png"),
    (chess.QUEEN, chess.WHITE): pygame.image.load("White_Queen.png"),
    (chess.KING, chess.WHITE): pygame.image.load("White_King.png"),
    (chess.PAWN, chess.BLACK): pygame.image.load("Black_Pawn.png"),
    (chess.ROOK, chess.BLACK): pygame.image.load("Black_Rook.png"),
    (chess.KNIGHT, chess.BLACK): pygame.image.load("Black_Knight.png"),
    (chess.BISHOP, chess.BLACK): pygame.image.load("Black_Bishop.png"),
    (chess.QUEEN, chess.BLACK): pygame.image.load("Black_Queen.png"),
    (chess.KING, chess.BLACK): pygame.image.load("Black_King.png"),
}

# Create a piece_value dictionary
piece_value = {
    chess.PAWN: 1,
    chess.ROOK: 5,
    chess.KNIGHT: 3,
    chess.BISHOP: 3,
    chess.QUEEN: 9,
    chess.KING: 100,
}

# Initialize the screen
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Chess Game")

# Variables to track selected piece and target square
selected_piece = None

# Define an enhanced evaluation function with a simplified piece-square table
def evaluate_board(board):
    score = 0
    for square in chess.SQUARES:
        piece = board.piece_at(square)
        if piece is not None:
            value = piece_value[piece.piece_type]
            score += value if piece.color == chess.WHITE else -value
            score += get_piece_square_value(piece, square, piece.color)
    return score

# Define a function to get a simplified piece square value
def get_piece_square_value(piece, square, color):
    # Simplified piece-square values
    piece_square_table = {
        chess.PAWN: [
            0, 0, 0, 0, 0, 0, 0, 0,
            50, 50, 50, 50, 50, 50, 50, 50,
            10, 10, 20, 30, 30, 20, 10, 10,
            5, 5, 10, 25, 25, 10, 5, 5,
            0, 0, 0, 20, 20, 0, 0, 0,
            5, -5, -10, 0, 0, -10, -5, 5,
            5, 10, 10, -20, -20, 10, 10, 5,
            0, 0, 0, 0, 0, 0, 0, 0
        ],
        chess.ROOK: [
            0, 0, 0, 0, 0, 0, 0, 0,
            5, 10, 10, 10, 10, 10, 10, 5,
            -5, 0, 0, 0, 0, 0, 0, -5,
            -5, 0, 0, 0, 0, 0, 0, -5,
            -5, 0, 0, 0, 0, 0, 0, -5,
            -5, 0, 0, 0, 0, 0, 0, -5,
            -5, 0, 0, 0, 0, 0, 0, -5,
            0, 0, 0, 5, 5, 0, 0, 0
        ],
        chess.KNIGHT: [
            -50, -40, -30, -30, -30, -30, -40, -50,
            -40, -20, 0, 0, 0, 0, -20, -40,
            -30, 0, 10, 15, 15, 10, 0, -30,
            -30, 5, 15, 20, 20, 15, 5, -30,
            -30, 0, 15, 20, 20, 15, 0, -30,
            -30, 5, 10, 15, 15, 10, 5, -30,
            -40, -20, 0, 5, 5, 0, -20, -40,
            -50, -40, -30, -30, -30, -30, -40, -50
        ],
        chess.BISHOP: [
            -20, -10, -10, -10, -10, -10, -10, -20,
            -10, 0, 0, 0, 0, 0, 0, -10,
            -10, 0, 5, 10, 10, 5, 0, -10,
            -10, 5, 5, 10, 10, 5, 5, -10,
            -10, 0, 10, 10, 10, 10, 0, -10,
            -10, 10, 10, 10, 10, 10, 10, -10,
            -10, 5, 0, 0, 0, 0, 5, -10,
            -20, -10, -10, -10, -10, -10, -10, -20
        ],
        chess.QUEEN: [
            -20, -10, -10, -5, -5, -10, -10, -20,
            -10, 0, 0, 0, 0, 0, 0, -10,
            -10, 0, 5, 5, 5, 5, 0, -10,
            -5, 0, 5, 5, 5, 5, 0, -5,
            0, 0, 5, 5, 5, 5, 0, -5,
            -10, 5, 5, 5, 5, 5, 5, -10,
            -10, 0, 5, 0, 0, 0, 0, -10,
            -20, -10, -10, -5, -5, -10, -10, -20
        ],
        chess.KING: [
            20, 30, 10, 0, 0, 10, 30, 20,
            20, 20, 0, 0, 0, 0, 20, 20,
            -10, -20, -20, -20, -20, -20, -20, -10,
            -20, -30, -30, -40, -40, -30, -30, -20,
            -30, -40, -40, -50, -50, -40, -40, -30,
            -30, -40, -40, -50, -50, -40, -40, -30,
            -30, -40, -40, -50, -50, -40, -40, -30,
            -30, -40, -40, -50, -50, -40, -40, -30
        ],
    }

    index = square if color == chess.WHITE else 63 - square
    return piece_square_table[piece.piece_type][index]

# Define the Alpha-Beta pruning algorithm
def alphabeta(board, depth, alpha, beta, maximizing_player):
    if depth == 0 or board.is_game_over():
        return evaluate_board(board)

    legal_moves = list(board.legal_moves)
    if maximizing_player:
        max_eval = float('-inf')
        for move in legal_moves:
            board.push(move)
            eval = alphabeta(board, depth - 1, alpha, beta, False)
            board.pop()
            max_eval = max(max_eval, eval)
            alpha = max(alpha, eval)
            if beta <= alpha:
                break
        return max_eval
    else:
        min_eval = float('inf')
        for move in legal_moves:
            board.push(move)
            eval = alphabeta(board, depth - 1, alpha, beta, True)
            board.pop()
            min_eval = min(min_eval, eval)
            beta = min(beta, eval)
            if beta <= alpha:
                break
        return min_eval

# Define a function to find the best move using Alpha-Beta pruning
def find_best_move(board, depth):
    best_move = None
    max_eval = float('-inf')
    legal_moves = list(board.legal_moves)
    for move in legal_moves:
        board.push(move)
        eval = alphabeta(board, depth - 1, float('-inf'), float('inf'), False)
        board.pop()
        if eval > max_eval:
            max_eval = eval
            best_move = move
    return best_move

# Game loop
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.MOUSEBUTTONDOWN:
            col, row = event.pos[0] // SQUARE_SIZE, event.pos[1] // SQUARE_SIZE
            square = chess.square(col, 7 - row)  # Convert to chess library's square format

            if selected_piece is None:
                if board.piece_at(square) is not None and board.piece_at(square).color == board.turn:
                    selected_piece = square
                else:
                    selected_piece = None
            else:
                move = chess.Move(selected_piece, square)

                # Check for pawn promotion
                if (
                    board.piece_at(selected_piece).piece_type == chess.PAWN
                    and chess.square_rank(square) in (0, 7)
                ):
                    # Replace pawn promotion with queen
                    move.promotion = chess.QUEEN

                if move in board.legal_moves:
                    board.push(move)

                    # Check for pawn promotion again after the move is pushed
                    if move.promotion == chess.QUEEN:
                        # Correct the color of the promoted piece
                        new_piece = chess.Piece(chess.QUEEN, not board.turn)  # Switch color
                        board.set_piece_at(square, new_piece)

                    # Make the AI move for black
                    if not board.is_game_over():
                        best_move = find_best_move(board, depth=3)
                        board.push(best_move)

                selected_piece = None

    screen.fill(LIGHT_BROWN)

    # Check if the game is over
    if board.is_game_over():
        if board.is_checkmate():
            message = "Checkmate!"
        elif board.is_stalemate():
            message = "Stalemate!"
        elif board.is_insufficient_material():
            message = "Insufficient Material!"
        else:
            message = "Draw!"

        # Draw the game over message
        font = pygame.font.Font(None, 36)
        text = font.render(message, True, (0, 0, 0))
        text_rect = text.get_rect(center=(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2))
        pygame.draw.rect(screen, LIGHT_GRAY, (0, 0, SCREEN_WIDTH, SCREEN_HEIGHT))
        screen.blit(text, text_rect)
    else:
        # Draw the chessboard and pieces
        for row in range(8):
            for col in range(8):
                color = WHITE if (row + col) % 2 == 0 else LIGHT_BROWN
                pygame.draw.rect(screen, color, (col * SQUARE_SIZE, row * SQUARE_SIZE, SQUARE_SIZE, SQUARE_SIZE))
                square = chess.square(col, 7 - row)
                piece = board.piece_at(square)
                if piece is not None:
                    image = piece_images[(piece.piece_type, piece.color)]
                    x = col * SQUARE_SIZE + SQUARE_SIZE // 2 - image.get_width() // 2
                    y = row * SQUARE_SIZE + SQUARE_SIZE // 2 - image.get_height() // 2
                    screen.blit(image, (x, y))

        if selected_piece is not None:
            col, row = chess.square_file(selected_piece), 7 - chess.square_rank(selected_piece)
            pygame.draw.rect(screen, GREEN, (col * SQUARE_SIZE, row * SQUARE_SIZE, SQUARE_SIZE, SQUARE_SIZE), 6)

        # Check for checks
        if board.is_check():
            king_square = board.king(board.turn)
            col, row = chess.square_file(king_square), 7 - chess.square_rank(king_square)
            pygame.draw.rect(screen, RED, (col * SQUARE_SIZE, row * SQUARE_SIZE, SQUARE_SIZE, SQUARE_SIZE), 6)

    pygame.display.flip()

pygame.quit()
