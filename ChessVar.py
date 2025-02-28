class ChessPiece:
    def __init__(self, letter):
        self._letter = letter

    def get_letter(self):
        if self._color == "white":
            return self._letter
        else:
            return self._letter.upper()


class Pawn(ChessPiece):
    def __init__(self, color):
        self._color = color
        self._letter = 'p'

    def get_color(self):
        return self._color


class Rook(ChessPiece):
    def __init__(self, color):
        self._color = color
        self._letter = 'r'

    def get_color(self):
        return self._color


class Knight(ChessPiece):
    def __init__(self, color):
        self._color = color
        self._letter = 'n'

    def get_color(self):
        return self._color


class Bishop(ChessPiece):
    def __init__(self, color):
        self._color = color
        self._letter = 'b'

    def get_color(self):
        return self._color


class Queen(ChessPiece):
    def __init__(self, color):
        self._color = color
        self._letter = 'q'

    def get_color(self):
        return self._color


class King(ChessPiece):
    def __init__(self, color):
        self._color = color
        self._letter = 'k'

    def get_color(self):
        return self._color



class ChessVar:
    def __init__(self):
        self._board = \
            [
            [Rook('white'), Knight('white'), Bishop('white'), Queen('white'), King('white'), Bishop('white'), Knight('white'), Rook('white')],
            [Pawn('white'), Pawn('white'), Pawn('white'), Pawn('white'), Pawn('white'), Pawn('white'), Pawn('white'), Pawn('white')],
            [' ', ' ', ' ', ' ', ' ', ' ', ' ', ' '],
            [' ', ' ', ' ', ' ', ' ', ' ', ' ', ' '],
            [' ', ' ', ' ', ' ', ' ', ' ', ' ', ' '],
            [' ', ' ', ' ', ' ', ' ', ' ', ' ', ' '],
            [Pawn('black'), Pawn('black'), Pawn('black'), Pawn('black'), Pawn('black'), Pawn('black'), Pawn('black'), Pawn('black')],
            [Rook('black'), Knight('black'), Bishop('black'), Queen('black'), King('black'), Bishop('black'), Knight('black'), Rook('black')]
            ]
        self._letter_dictionary = {
            'a': 0,
            'b': 1,
            'c': 2,
            'd': 3,
            'e': 4,
            'f': 5,
            'g': 6,
            'h': 7,
        }

    def get_board(self):
        curr_board = \
            [
            ['', '', '', '', '', '', '', ''],
            ['', '', '', '', '', '', '', ''],
            ['', '', '', '', '', '', '', ''],
            ['', '', '', '', '', '', '', ''],
            ['', '', '', '', '', '', '', ''],
            ['', '', '', '', '', '', '', ''],
            ['', '', '', '', '', '', '', ''],
            ['', '', '', '', '', '', '', '']
            ]
        curr_row_index = 0
        curr_square_index = 0
        for row in self._board:
            for square in row:
                if square == ' ':
                    curr_board[curr_row_index][curr_square_index] = ' '
                else:
                    curr_board[curr_row_index][curr_square_index] = square.get_letter()
                curr_square_index += 1
            curr_row_index += 1
            curr_square_index = 0
        curr_row_index = 0
        return curr_board

    def get_game_state(self):
        return "UNFINISHED"

    def make_move(self, mov_from):
        if self._board[int(mov_from[1]) - 1][self._letter_dictionary[mov_from[0]]] == ' ':
            return False
        else:
            return True



chess_game = ChessVar()
print(chess_game.make_move('b2'))
print(chess_game.make_move('h1'))