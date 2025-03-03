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
        self._game_state = "UNFINISHED"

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
                    curr_board[curr_row_index][curr_square_index] = square.set_board_letter()
                curr_square_index += 1
            curr_row_index += 1
            curr_square_index = 0
        return curr_board

    def get_game_state(self):
        return self._game_state

    def set_game_state(self, game_state):
        self._game_state = game_state

    def make_move(self, mov_from, mov_to):
        # Precondition checks for legal moves for any piece
        if self.get_game_state() != 'UNFINISHED':
            return False
        if int(mov_from[1]) > 7 or int(mov_from[1]) < 0 or mov_from[0] not in self._letter_dictionary:
            return False
        if int(mov_to[1]) > 7 or int(mov_to[1]) < 0 or mov_to[0] not in self._letter_dictionary:
            return False
        if mov_from == mov_to:
            return False
        if self._board[int(mov_from[1]) - 1][self._letter_dictionary[mov_from[0]]] == ' ':
            return False

        # Specific piece movement checks
        else:
            moving_piece = self._board[int(mov_from[1]) - 1][self._letter_dictionary[mov_from[0]]]
            mov_to_space = self._board[int(mov_to[1]) - 1][self._letter_dictionary[mov_to[0]]]

            # Check if moving piece is a pawn
            if moving_piece.get_letter() == 'p':
                # If there is 0 vertical movement, return false
                if int(mov_to[1]) - int(mov_from[1]) == 0:
                    return False
                # If the pawn has not yet moved (able to move 2)
                elif moving_piece.get_max_ver_move() == 2:
                    # If the pawn is trying to move more than 2 vertical spaces
                    if int(mov_to[1]) - int(mov_from[1]) > moving_piece.get_max_ver_move():
                        return False
                    # If the pawn is moving exactly 2 vertical spaces
                    if int(mov_to[1]) - int(mov_from[1]) == 2:
                        # If the pawn is trying to move horizontally on 2-space move or trying to occupy occupied space return false
                        if self._letter_dictionary[mov_to[0]] - self._letter_dictionary[mov_from[0]] != 0 or \
                                mov_to_space != ' ':
                            return False
                        # If the intermediate space is occupied, return false
                        if self._board[int(mov_to[1]) - 2][self._letter_dictionary[mov_to[0]]] != ' ':
                            return False
                        # Otherwise, pawn is able to move, update board and piece accordingly
                        else:
                            moving_piece.set_max_ver_move(1)
                            self._board[int(mov_to[1]) - 1][self._letter_dictionary[mov_to[0]]] = moving_piece
                            self._board[int(mov_from[1]) - 1][self._letter_dictionary[mov_from[0]]] = ' '
                            return True
                    # If the pawn is trying to move exactly one vertical space
                    if int(mov_to[1]) - int(mov_from[1]) == 1:
                        # If the pawn is not moving horizontally at all
                        if self._letter_dictionary[mov_to[0]] - self._letter_dictionary[mov_from[0]] == 0:
                            # If the destination space is already occupied, return false
                            if mov_to_space != ' ':
                                return False
                            # Otherwise, pawn can move, update accordingly
                            else:
                                moving_piece.set_max_ver_move(1)
                                self._board[int(mov_to[1]) - 1][self._letter_dictionary[mov_to[0]]] = moving_piece
                                self._board[int(mov_from[1]) - 1][self._letter_dictionary[mov_from[0]]] = ' '
                                return True
                        # If pawn is attempting a legal horizontal move
                        if self._letter_dictionary[mov_to[0]] - self._letter_dictionary[mov_from[0]] == 1 or \
                                self._letter_dictionary[mov_to[0]] - self._letter_dictionary[mov_from[0]] == -1:
                            # Check if there is a piece of the opposite color to capture, if so update accordingly
                            if mov_to_space != ' ' and mov_to_space.get_color() != moving_piece.get_color():
                                moving_piece.set_max_ver_move(1)
                                # Check Win Condition
                                if mov_to_space.get_letter() == "k":
                                    if moving_piece.get_color() == "white":
                                        self.set_game_state("WHITE_WON")
                                    else:
                                        self.set_game_state("BLACK_WON")
                                self._board[int(mov_to[1]) - 1][self._letter_dictionary[mov_to[0]]] = moving_piece
                                self._board[int(mov_from[1]) - 1][self._letter_dictionary[mov_from[0]]] = ' '
                                return True
                            # Return false if space is empty, the pawn is attempting to move too far horizontally, or
                            # attempting to capture a piece of its own color
                            else:
                                return False
                # If the pawn has already moved
                else:
                    # If the pawn is attempting to move more than 1 vertical space return false
                    if int(mov_to[1]) - int(mov_from[1]) > moving_piece.get_max_ver_move():
                        return False
                    # If the pawn is attempting to move 1 vertical space
                    else:
                        # If the pawn is not moving horizontally at all
                        if self._letter_dictionary[mov_to[0]] - self._letter_dictionary[mov_from[0]] == 0:
                            # If the destination space is already occupied, return false
                            if mov_to_space != ' ':
                                return False
                            # Otherwise, pawn can move, update accordingly
                            else:
                                self._board[int(mov_to[1]) - 1][self._letter_dictionary[mov_to[0]]] = moving_piece
                                self._board[int(mov_from[1]) - 1][self._letter_dictionary[mov_from[0]]] = ' '
                                return True
                        # If pawn is attempting a horizontal move
                        if self._letter_dictionary[mov_to[0]] - self._letter_dictionary[mov_from[0]] == 1 or \
                                self._letter_dictionary[mov_to[0]] - self._letter_dictionary[mov_from[0]] == -1:
                            # Check if there is a piece to capture, if so update accordingly
                            if mov_to_space != ' ' and mov_to_space.get_color() != moving_piece.get_color():
                                # Check win condition
                                if mov_to_space.get_letter() == "k":
                                    if moving_piece.get_color() == "white":
                                        self.set_game_state("WHITE_WON")
                                    else:
                                        self.set_game_state("BLACK_WON")
                                self._board[int(mov_to[1]) - 1][self._letter_dictionary[mov_to[0]]] = moving_piece
                                self._board[int(mov_from[1]) - 1][self._letter_dictionary[mov_from[0]]] = ' '
                                return True
                            # Return false if space is empty or pawn is attempting to move too far horizontally, or
                            # attempting to capture a piece of its own color.
                            else:
                                return False

            # Check if moving piece is a rook
            elif moving_piece.get_letter() == 'r':
                return True

            # Check if moving piece is a knight
            elif moving_piece.get_letter() == 'n':
                return True

            # Check if moving piece is a bishop
            elif moving_piece.get_letter() == 'b':
                return True

            # Check if moving piece is a queen
            elif moving_piece.get_letter() == 'q':
                return True

            # Check if moving piece is a king
            else:
                return True


class ChessPiece:
    def __init__(self, letter, max_hor_move, max_ver_move):
        self._letter = letter
        self._max_hor_move = max_hor_move
        self._max_ver_move = max_ver_move

    def set_board_letter(self):
        if self._color == "white":
            return self._letter
        else:
            return self._letter.upper()

    def get_letter(self):
        return self._letter

    def get_max_ver_move(self):
        return self._max_ver_move

    def get_max_hor_move(self):
        return self._max_hor_move

    def set_max_ver_move(self, val):
        self._max_ver_move = val



class Pawn(ChessPiece):
    def __init__(self, color):
        self._letter = 'p'
        self._color = color
        self._max_hor_move = 1
        self._max_ver_move = 2


class Rook(ChessPiece):
    def __init__(self, color):
        self._color = color
        self._letter = 'r'
        self._max_hor_move = 7
        self._max_ver_move = 7


class Knight(ChessPiece):
    def __init__(self, color):
        self._color = color
        self._letter = 'n'
        self._max_hor_move = 2
        self._max_ver_move = 2


class Bishop(ChessPiece):
    def __init__(self, color):
        self._color = color
        self._letter = 'b'
        self._max_hor_move = 7
        self._max_ver_move = 7


class Queen(ChessPiece):
    def __init__(self, color):
        self._color = color
        self._letter = 'q'
        self._max_hor_move = 7
        self._max_ver_move = 7


class King(ChessPiece):
    def __init__(self, color):
        self._color = color
        self._letter = 'k'
        self._max_hor_move = 1
        self._max_ver_move = 1



chess_game = ChessVar()
print(chess_game.get_game_state())
print(chess_game.get_board())
print(chess_game.make_move('b2', 'b4'))
print(chess_game.get_board())
print(chess_game.get_game_state())