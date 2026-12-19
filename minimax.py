import chess
import eval
import preorderMoves
import chess.polyglot


class MiniMaxSearcher:
    def __init__(self, depth=3):
        self.depth = depth
        self.transposition_table = {}  # Key -> {depth, score, flag, best_move}

    def compute_hash(self, board):
        position_hash = chess.polyglot.zobrist_hash(board)
        return (
            position_hash,
            board.halfmove_clock,
            board.is_repetition(2),
            board.is_repetition(3),
            board.is_repetition(5),
        )

    def get_best_move(self, board):
        best_move = None

        # Iterative Deepening
        for current_depth in range(1, self.depth + 1):
            move = self.minimax_root(board, current_depth)
            if move:
                best_move = move

        return best_move

    def minimax(self, depth, board, alpha, beta):
        board_hash = self.compute_hash(board)
        tt_entry = self.transposition_table.get(board_hash)
        original_alpha = alpha
        original_beta = beta

        if tt_entry and tt_entry['depth'] >= depth:
             if tt_entry['flag'] == 'exact':
                 return tt_entry['score']
             elif tt_entry['flag'] == 'lowerbound': # Alpha
                 alpha = max(alpha, tt_entry['score'])
             elif tt_entry['flag'] == 'upperbound': # Beta
                 beta = min(beta, tt_entry['score'])

             if alpha >= beta:
                 return tt_entry['score']

        is_maximising_player = board.turn == chess.WHITE
        # If the board is a checkmate, then return +-infinity as this is the worst/best move available
        if board.is_checkmate():
            if board.turn == chess.WHITE:
                score = -1000000
            else:
                score = 1000000
            self.transposition_table[board_hash] = {
                'depth': depth,
                'score': score,
                'flag': 'exact',
                'best_move': None,
            }
            return score

        # If the game is over in any other way, usually a draw, then return 0
        if board.is_game_over():
            score = 0
            self.transposition_table[board_hash] = {
                'depth': depth,
                'score': score,
                'flag': 'exact',
                'best_move': None,
            }
            return score

        # If the algorithm is at the bottom of the tree, then just return the board's evaluation
        if depth == 0:
            score = eval.eval(board)
            self.transposition_table[board_hash] = {
                'depth': depth,
                'score': score,
                'flag': 'exact',
                'best_move': None,
            }
            return score

        # Get all legal moves and order them in a rough order.
        # If there are no legal moves then return 0
        legal_moves = preorderMoves.orderedMoves(board)
        if not legal_moves:
            score = 0
            self.transposition_table[board_hash] = {
                'depth': depth,
                'score': score,
                'flag': 'exact',
                'best_move': None,
            }
            return score

        # Run the main MiniMax algortitm
        if is_maximising_player:
            best_score = -1000000
            best_move = None
            for move in legal_moves:
                board.push(move)
                score = self.minimax(depth - 1, board, alpha, beta)
                board.pop()

                if score > best_score:
                    best_score = score
                    best_move = move
                alpha = max(alpha, best_score)
                if beta <= alpha:
                    break
            stored_score = best_score
        else:
            best_score = 1000000
            best_move = None
            for move in legal_moves:
                board.push(move)
                score = self.minimax(depth - 1, board, alpha, beta)
                board.pop()

                if score < best_score:
                    best_score = score
                    best_move = move
                beta = min(beta, best_score)
                if beta <= alpha:
                    break
            stored_score = best_score

        if stored_score <= original_alpha:
            flag = 'upperbound'
        elif stored_score >= original_beta:
            flag = 'lowerbound'
        else:
            flag = 'exact'

        self.transposition_table[board_hash] = {
            'depth': depth,
            'score': stored_score,
            'flag': flag,
            'best_move': best_move,
        }
        return stored_score


    def minimax_root(self, board, depth:int):
        if depth is not None:
            self.depth = depth

        is_maximising_player = board.turn == chess.WHITE
        # Get all legal moves and order them in a rough order
        legal_moves = preorderMoves.orderedMoves(board)

        # If there are no legal moves then stop
        if not legal_moves:
            return None

        board_hash = self.compute_hash(board)
        tt_entry = self.transposition_table.get(board_hash)
        if tt_entry and tt_entry.get('best_move') in legal_moves:
            tt_move = tt_entry['best_move']
            legal_moves.remove(tt_move)
            legal_moves.insert(0, tt_move)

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
            score = self.minimax(self.depth - 1, board, -1000000, 1000000)
            board.pop()

            # If the move is better than the previous best move, mark it as the best move
            if (is_maximising_player and score > best_score) or (not is_maximising_player and score < best_score):
                best_score = score
                best_move = move

        if best_move is not None:
            self.transposition_table[board_hash] = {
                'depth': self.depth,
                'score': best_score,
                'flag': 'exact',
                'best_move': best_move,
            }

        return best_move