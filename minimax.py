import chess
import eval
import preorderMoves


INFINITY = 1_000_000
MATE_SCORE = 1_000_000


class MiniMaxSearcher:
    def __init__(self, depth: int = 3):
        self.depth = depth

    def get_best_move(self, board: chess.Board):
        best_move = None

        for current_depth in range(1, self.depth + 1):
            move = self.minimax_root(board, current_depth)
            if move:
                best_move = move

        return best_move

    def minimax(
        self,
        depth: int,
        board: chess.Board,
        alpha: int,
        beta: int,
    ) -> int:
        is_maximising_player = board.turn == chess.WHITE
        if board.is_checkmate():
            return -MATE_SCORE if board.turn == chess.WHITE else MATE_SCORE

        if board.is_game_over():
            return 0

        if depth == 0:
            return eval.eval(board)

        legal_moves = preorderMoves.orderedMoves(board)
        if not legal_moves:
            return 0

        if is_maximising_player:
            best_score = -INFINITY
            for move in legal_moves:
                board.push(move)
                score = self.minimax(depth - 1, board, alpha, beta)
                board.pop()

                if score > best_score:
                    best_score = score
                alpha = max(alpha, best_score)
                if beta <= alpha:
                    break
        else:
            best_score = INFINITY
            for move in legal_moves:
                board.push(move)
                score = self.minimax(depth - 1, board, alpha, beta)
                board.pop()

                if score < best_score:
                    best_score = score
                beta = min(beta, best_score)
                if beta <= alpha:
                    break

        return best_score

    def minimax_root(self, board: chess.Board, depth: int):
        self.depth = depth
        is_maximising_player = board.turn == chess.WHITE
        legal_moves = preorderMoves.orderedMoves(board)

        if not legal_moves:
            return None

        best_score = -INFINITY if is_maximising_player else INFINITY
        best_move = None

        for move in legal_moves:
            board.push(move)

            if board.is_checkmate():
                board.pop()
                return move

            score = self.minimax(self.depth - 1, board, -INFINITY, INFINITY)
            board.pop()

            is_better_move = (
                is_maximising_player and score > best_score
            ) or (
                not is_maximising_player and score < best_score
            )
            if is_better_move:
                best_score = score
                best_move = move

        return best_move
