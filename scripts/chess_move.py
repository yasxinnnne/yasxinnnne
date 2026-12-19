import os, json, re, html
from pathlib import Path
import chess, chess.svg
event=json.loads(Path(os.environ["GITHUB_EVENT_PATH"]).read_text())
title=event["issue"]["title"]
match=re.fullmatch(r"Chess: ([a-h][1-8][a-h][1-8][qrbn]?)",title.strip(),re.I)
if not match: raise SystemExit("Use Chess: e2e4")
state=Path("chess.fen")
board=chess.Board(state.read_text().strip()) if state.exists() else chess.Board()
move=chess.Move.from_uci(match.group(1).lower())
if move not in board.legal_moves: raise SystemExit("Illegal move")
board.push(move)
state.write_text(board.fen()+"\n")
Path("chess.svg").write_text(chess.svg.board(board=board,lastmove=move,size=360,colors={"square light":"#e7d9cb","square dark":"#a54b5d","margin":"#0b101a","coord dark":"#ffffff","coord light":"#ffffff"}))
