# AI Chess Engine

A playable chess game in Python where you play White against a computer opponent.
The AI picks its moves with the **minimax algorithm and alpha-beta pruning**,
scoring positions by material and piece placement.

![Game screenshot](docs/screenshot.png)

## About this project

I built this in 2023–2024 in high school, as one of my first larger programming projects. I'm not an advanced programmer, and I had a lot of help: I learned from tutorials, guides and other sources and adapted ideas and code from them. My part was putting those pieces together into one working game and understanding how they fit, from drawing the board to how the AI searches and scores positions.

In 2026 I published it here. While preparing it I had help from an AI assistant to fix bugs in the AI's evaluation and move search and to make the piece images. The original version is the first commit.

## Features

- Full chess rules (castling, en passant, promotion, check, checkmate, stalemate) via [python-chess](https://python-chess.readthedocs.io/)
- Click-to-move interface built with Pygame
- Selected piece highlighted in green, king in check highlighted in red
- AI opponent searching 3 moves (plies) ahead
- Game-over screen for checkmate, stalemate and draws

## How the AI works

**1. Evaluating a position** (`evaluate_board`)

Every piece gets a score from White's point of view (positive is good for White, negative is good for Black):

- **Material:** pawn 100, knight 320, bishop 330, rook 500, queen 900.
- **Position:** a *piece-square table* for each piece type adds a bonus or penalty for where the piece stands. For example, knights score higher in the centre, and pawns score higher the further they advance.

**2. Searching ahead** (`alphabeta`)

The engine builds a tree of possible moves 3 plies deep. White picks the move with the highest score and Black the lowest (that's minimax). **Alpha-beta pruning** skips branches that can't change the final decision, so the search is much faster without changing the result. Checkmates are scored above any material advantage, and faster mates are preferred.

**3. Choosing a move** (`find_best_move`)

The engine runs the search for each legal move and plays the one with the best score.

## Getting started

Requires Python 3.9+.

```bash
git clone https://github.com/rxzr2121/ai-chess-engine.git
cd ai-chess-engine
pip install -r requirements.txt
python main.py
```

Click a white piece, then click the square you want to move it to. The AI replies as Black.

> `requirements.txt` installs [pygame-ce](https://pyga.me/), a community-maintained version of Pygame that supports the newest Python versions. If you already have the classic `pygame` package installed, that works too.

## Project structure

```
ai-chess-engine/
├── main.py              # game loop, board drawing, evaluation and search
├── assets/pieces/       # piece images (White_King.png, Black_Pawn.png, ...)
├── tools/make_pieces.py # draws and generates the piece images (needs Pillow)
└── docs/screenshot.png
```

The piece images are drawn from code in `tools/make_pieces.py`. Run `pip install pillow` and then `python tools/make_pieces.py` to regenerate them.

## Ideas for improvement

- Move ordering (search captures first) so alpha-beta prunes more and can search deeper
- Iterative deepening with a time limit
- Letting the player choose a side and the AI difficulty
- Running the AI on a separate thread so the window stays responsive while it thinks
