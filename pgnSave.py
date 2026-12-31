import chess
import chess.pgn
import yaml
import datetime

def pgnSave(board: chess.Board, playerColor):
    with open("pgnConfig.yaml") as yamlFile:
        data = yaml.load(yamlFile, Loader=yaml.FullLoader)
    game = chess.pgn.Game.from_board(board)
    game.headers["Event"] = data["event"]
    game.headers["Site"] = data["site"]
    date = datetime.datetime.now()
    game.headers["Date"] = date.strftime("%Y.%m.%d")
    game.headers["Round"] = data["round"]

    if playerColor == chess.WHITE:
        game.headers["White"] = data["playerName"]
        game.headers["Black"] = data["computerName"]
    if playerColor == chess.BLACK:
        game.headers["White"] = data["computerName"]
        game.headers["Black"] = data["playerName"]
    if playerColor == None:
        game.headers["White"] = data["computerName"]
        game.headers["Black"] = data["computerName"]

    
    pgn = str(game)
    with open("game.pgn", "w") as f:
        f.write(pgn)