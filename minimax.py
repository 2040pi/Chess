import chess
import eval
import preorderMoves

def minimax(depth, board, alpha, beta, is_maximising_player):
    # If the board is a checkmate, then return +-infinity as this is the worst/best move available
    if board.is_checkmate():
        if board.turn == chess.WHITE:
            return -1000000 + depth
        return 1000000 - depth

    # If the game is over in any other way, usually a draw, then return 0
    if board.is_game_over():
        return 0

    # If the algorithm is at the bottom of the tree, then just return the board's evaluation
    if depth == 0:
        return eval.eval(board)

    # Get all legal moves and order them in a rough order.
    # If there are no legal moves then return 0 
    legal_moves = preorderMoves.orderedMoves(board)
    if not legal_moves:
        return 0

    # Run the main MiniMax algortitm
    if is_maximising_player:
        best_score = -1000000
        for move in legal_moves:
            board.push(move)
            score = minimax(depth - 1, board, alpha, beta, False)
            board.pop()

            best_score = max(best_score, score)
            alpha = max(alpha, best_score)
            if beta <= alpha:
                break
        return best_score
    else:
        best_score = 1000000
        for move in legal_moves:
            board.push(move)
            score = minimax(depth - 1, board, alpha, beta, True)
            board.pop()

            best_score = min(best_score, score)
            beta = min(beta, best_score)
            if beta <= alpha:
                break
        return best_score


def minimax_root(depth, board, is_maximising_player=True):
    # Get all legal moves and order them in a rough order
    legal_moves = preorderMoves.orderedMoves(board)

    # If there are no legal moves then stop
    if not legal_moves:
        return None

    # Setup MiniMax variables
    best_score = -1000000 if is_maximising_player else 1000000
    best_move = None

    # Test all the legal moves
    for move in legal_moves:
        board.push(move)

        # If the move is a checkmate, return it as there are no better moves
        if board.is_checkmate():
            board.pop()
            return move

        # Go down another layer
        score = minimax(depth - 1, board, -1000000, 1000000, not is_maximising_player)
        board.pop()

        # If the move is better than the previous best move, mark it as the best move
        if (is_maximising_player and score > best_score) or (not is_maximising_player and score < best_score):
            best_score = score
            best_move = move

    return best_move