from flask import Flask, render_template, request, jsonify
import random

app = Flask(__name__)

def ai_move(board):
    wins = [
        [0,1,2],[3,4,5],[6,7,8],
        [0,3,6],[1,4,7],[2,5,8],
        [0,4,8],[2,4,6]
    ]

    # Try to win
    for i in range(9):
        if board[i] == '':
            board[i] = 'O'
            if any(all(board[j] == 'O' for j in w) for w in wins):
                return i
            board[i] = ''

    # Block player
    for i in range(9):
        if board[i] == '':
            board[i] = 'X'
            if any(all(board[j] == 'X' for j in w) for w in wins):
                return i
            board[i] = ''

    # Random move
    empty = [i for i, v in enumerate(board) if v == '']
    return random.choice(empty)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/move", methods=["POST"])
def move():
    data = request.json
    return jsonify({"ai_move": ai_move(data["board"])})


if __name__ == "__main__":
    app.run(debug=True)