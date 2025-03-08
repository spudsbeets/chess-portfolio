# Author: Sean Miller
# GitHub username: spudsbeets
# Date: 03.07.25
# Description: This file contains several classes which allow a user to create a chess game template,
# make moves, see the state of the board and the game, and create chess pieces to populate the board.

class ChessVar:
    """
    This class represents the creation of an initial chess match. It initializes the board with pieces
    in their proper place, includes a dictionary which correlates letters to their proper index, and a game
    state data member. With this class, a user can get the current state of the board and the current state
    of the game, regarding whether victory has been achieved and by whom. Finally, the beefiest
    method is make_move(), which determines whether a move is legal and updates the board accordingly. This class
    is dependent on the ChessPiece class and all the inherited classes flowing from it. get_board() is also
    specifically dependent on set_board_letter() in ChessPiece to provide a representation of the current board.
    """

    def __init__(self):
        """
        This initializes a normal chess board setup, with a dictionary that allows indexes to correlate with
        their respective letters for the make_move() method, and initializes the game state to "UNFINISHED".
        Additionally, there is a boolean toggle for whose turn it is.
        """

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
        self._num_dictionary = {
            '8': 0,
            '7': 1,
            '6': 2,
            '5': 3,
            '4': 4,
            '3': 5,
            '2': 6,
            '1': 7,
        }
        self._game_state = "UNFINISHED"
        self._white_turn = True

    def get_board(self):
        """
        This method provides a representation of the current board with white pieces indicated by lowercase
        letters and black pieces indicated by uppercase letters. It accomplishes this by looping through the
        self._board data member and checking for color when encountering a non-empty space. Then populating
        the curr_board array accordingly.
        """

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
        """This provides the user with a getter for the game state."""

        return self._game_state


    def execute_move(self, from_space, to_space, piece, board):
        """
        This method allows a few lines of code to move pieces and return True to be condensed into a
        single line since it is being written a dozen or so times throughout the program.
        """

        board[self._num_dictionary[to_space[1]]][self._letter_dictionary[to_space[0]]] = piece
        board[self._num_dictionary[from_space[1]]][self._letter_dictionary[from_space[0]]] = ' '
        return True


    def make_move(self, mov_from, mov_to):
        """
        This method determines whether a move is legal and updates the board accordingly. mov_from
        indicates the starting position it is given, mov_to indicates the ending position that
        the user desires for the piece. It will return True and update the board if the move is legal
        otherwise it will return False.
        """

        moving_piece = self._board[self._num_dictionary[mov_from[1]]][self._letter_dictionary[mov_from[0]]]
        mov_to_space = self._board[self._num_dictionary[mov_to[1]]][self._letter_dictionary[mov_to[0]]]

        # Precondition checks for legal moves for any piece
        if self._game_state != 'UNFINISHED':
            return False
        if self._num_dictionary[mov_from[1]] > 7 or self._num_dictionary[mov_from[1]] < 0 or mov_from[0] not in self._letter_dictionary:
            return False
        if self._num_dictionary[mov_to[1]] > 7 or self._num_dictionary[mov_to[1]] < 0 or mov_to[0] not in self._letter_dictionary:
            return False
        if mov_from == mov_to:
            return False
        if moving_piece == ' ':
            return False
        if moving_piece.get_color() == 'white' and not self._white_turn:
            return False
        if moving_piece.get_color() == 'black' and self._white_turn:
            return False

        # Specific piece movement checks
        else:
            # Check if moving piece is a pawn
            if moving_piece.get_letter() == 'p':
                # If there is 0 vertical movement, return false
                if int(mov_to[1]) - int(mov_from[1]) == 0:
                    return False
                # If the pawn is trying to move more than maximum allowed vertical spaces
                if int(mov_to[1]) - int(mov_from[1]) > moving_piece.get_max_ver_move() or \
                        int(mov_to[1]) - int(mov_from[1]) < -moving_piece.get_max_ver_move():
                    return False
                # If the pawn is moving exactly 2 vertical spaces
                if int(mov_to[1]) - int(mov_from[1]) == 2 or int(mov_to[1]) - int(mov_from[1]) == -2:
                    # If the pawn is trying to move horizontally on 2-space move or trying to occupy occupied space return false
                    if self._letter_dictionary[mov_to[0]] - self._letter_dictionary[mov_from[0]] != 0 or \
                            mov_to_space != ' ':
                        return False
                    # If the intermediate space is occupied (white), return false
                    if self._board[self._num_dictionary[mov_to[1]] - 1][self._letter_dictionary[mov_to[0]]] != ' ' and \
                            moving_piece.get_color() == 'white':
                        return False
                    # If the intermediate space is occupied (black), return false
                    if self._board[self._num_dictionary[mov_to[1]] + 1][self._letter_dictionary[mov_to[0]]] != ' ' and \
                            moving_piece.get_color() == 'black':
                        return False
                    # Check if pawn is tyring to move backwards based on color
                    if int(mov_to[1]) - int(mov_from[1]) == -2 and moving_piece.get_color() == 'black':
                        return False
                    if int(mov_to[1]) - int(mov_from[1]) == 2 and moving_piece.get_color() == 'white':
                        return False
                    # Otherwise, pawn is able to move, update board and piece accordingly
                    else:
                        if moving_piece.get_max_ver_move() == 2:
                            moving_piece.set_max_ver_move(1)
                        self._white_turn = not self._white_turn
                        return self.execute_move(mov_from, mov_to, moving_piece, self._board)
                # If the pawn is trying to move exactly one vertical space
                if int(mov_to[1]) - int(mov_from[1]) == 1 or int(mov_to[1]) - int(mov_from[1]) == -1:
                    # Check if pawn is trying to move backwards based on color
                    if int(mov_to[1]) - int(mov_from[1]) == -1 and moving_piece.get_color() == 'black':
                        return False
                    if int(mov_to[1]) - int(mov_from[1]) == 1 and moving_piece.get_color() == 'white':
                        return False
                    # If the pawn is not moving horizontally at all
                    if self._letter_dictionary[mov_to[0]] - self._letter_dictionary[mov_from[0]] == 0:
                        # If the destination space is already occupied, return false
                        if mov_to_space != ' ':
                            return False
                        # Otherwise, pawn can move, update accordingly
                        else:
                            if moving_piece.get_max_ver_move() == 2:
                                moving_piece.set_max_ver_move(1)
                            self._white_turn = not self._white_turn
                            return self.execute_move(mov_from, mov_to, moving_piece, self._board)
                    # If pawn is attempting a legal horizontal move
                    if self._letter_dictionary[mov_to[0]] - self._letter_dictionary[mov_from[0]] == 1 or \
                            self._letter_dictionary[mov_to[0]] - self._letter_dictionary[mov_from[0]] == -1:
                        # Check if there is a piece of the opposite color to capture, if so update accordingly
                        if mov_to_space != ' ' and mov_to_space.get_color() != moving_piece.get_color():
                            if moving_piece.get_max_ver_move() == 2:
                                moving_piece.set_max_ver_move(1)
                            # Check Win Condition
                            if mov_to_space.get_letter() == "k":
                                if moving_piece.get_color() == "white":
                                    self._game_state = "WHITE_WON"
                                else:
                                    self._game_state = "BLACK_WON"
                            self._white_turn = not self._white_turn
                            return self.execute_move(mov_from, mov_to, moving_piece, self._board)
                        # Return false if space is empty, the pawn is attempting to move too far horizontally, or
                        # attempting to capture a piece of its own color
                        else:
                            return False

            # Check if moving piece is a rook
            elif moving_piece.get_letter() == 'r':
                # If the rook is attempting any kind of diagonal movement return False
                if mov_to[1] != mov_from[1] and mov_to[0] != mov_from[0]:
                    return False
                # If the rook is attempting to capture a piece of its own color
                elif mov_to_space != ' ' and mov_to_space.get_color() == moving_piece.get_color():
                    return False
                # If the rook is attempting horizontal movement without vertical movement
                elif mov_to[1] == mov_from[1]:
                    # If rook is moving left
                    second_range = self._letter_dictionary[mov_to[0]]
                    stable_index = self._num_dictionary[mov_to[1]]
                    if self._letter_dictionary[mov_to[0]] < self._letter_dictionary[mov_from[0]]:
                        first_range = self._letter_dictionary[mov_from[0]] - 1
                        back_or_forward = -1
                    # If rook is moving right
                    else:
                        first_range = self._letter_dictionary[mov_from[0]] + 1
                        back_or_forward = 1
                    # Check to see if any intermediate spaces are occupied, if so return False
                    for index in range(first_range, second_range, back_or_forward):
                        if self._board[stable_index][index] != ' ':
                            return False
                # If the rook is attempting vertical movement without horizontal movement
                else:
                    second_range = self._num_dictionary[mov_to[1]]
                    stable_index = self._letter_dictionary[mov_to[0]]
                    # If the rook is attempting to move forward
                    if int(mov_from[1]) > int(mov_to[1]):
                        first_range = self._num_dictionary[mov_from[1]] + 1
                        back_or_forward = -1
                    # If the rook is attempting to move backwards
                    else:
                        first_range = self._num_dictionary[mov_from[1]] - 1
                        back_or_forward = 1
                    for index in range(first_range, second_range, back_or_forward):
                        if self._board[index][stable_index] != ' ':
                            return False
                    # If no intermediate spaces are occupied, movement is legal, update accordingly
                    # If rook is occupying an empty space
                if mov_to_space != ' ':
                    # Check for win conditions
                    if mov_to_space.get_letter() == "k":
                        if moving_piece.get_color() == "white":
                            self._game_state = "WHITE_WON"
                        else:
                            self._game_state = "BLACK_WON"
                self._white_turn = not self._white_turn
                return self.execute_move(mov_from, mov_to, moving_piece, self._board)

            # Check if moving piece is a knight
            elif moving_piece.get_letter() == 'n':
                # If knight attempts move where they do not move both horizontally and vertically, return false
                if int(mov_to[1]) - int(mov_from[1]) == 0 or \
                    self._letter_dictionary[mov_to[0]] - self._letter_dictionary[mov_from[0]] == 0:
                    return False
                # If knight is attempting a move in which it does not move 2 spaces either vertically or horizontally,
                # return false
                if (int(mov_to[1]) - int(mov_from[1]) != 2 and int(mov_to[1]) - int(mov_from[1]) != -2) and \
                        (self._letter_dictionary[mov_to[0]] - self._letter_dictionary[mov_from[0]] != 2 and
                            self._letter_dictionary[mov_to[0]] - self._letter_dictionary[mov_from[0]] != -2):
                    return False
                # If knight is attempting a move in which it does not move 1 space either vertically or horizontally,
                # return false
                if (int(mov_to[1]) - int(mov_from[1]) != 1 and int(mov_to[1]) - int(mov_from[1]) != -1) and \
                        (self._letter_dictionary[mov_to[0]] - self._letter_dictionary[mov_from[0]] != 1 and
                            self._letter_dictionary[mov_to[0]] - self._letter_dictionary[mov_from[0]] != -1):
                     return False
                # If knight is attempting a move in which it moves 2 spaces both vertically and horizontally,
                # return false
                if (int(mov_to[1]) - int(mov_from[1]) == 2 or int(mov_to[1]) - int(mov_from[1]) == -2) and \
                        (self._letter_dictionary[mov_to[0]] - self._letter_dictionary[mov_from[0]] == 2 or
                            self._letter_dictionary[mov_to[0]] - self._letter_dictionary[mov_from[0]] == -2):
                    return False
                # If knight is attempting a move in which it moves 1 space both vertically and horizontally,
                # return false
                if (int(mov_to[1]) - int(mov_from[1]) == 1 or int(mov_to[1]) - int(mov_from[1]) == -1) and \
                        (self._letter_dictionary[mov_to[0]] - self._letter_dictionary[mov_from[0]] == 1 or
                            self._letter_dictionary[mov_to[0]] - self._letter_dictionary[mov_from[0]] == -1):
                    return False
                # If knight is moving to an empty space
                if mov_to_space == ' ':
                    self._white_turn = not self._white_turn
                    return self.execute_move(mov_from, mov_to, moving_piece, self._board)
                # If knight is attempting to capture a piece
                else:
                    # If knight attempts to capture ally piece
                    if mov_to_space.get_color() == moving_piece.get_color():
                        return False
                    # Move is legal, update accordingly
                    else:
                        # Check for win conditions
                        if mov_to_space.get_letter() == "k":
                            if moving_piece.get_color() == "white":
                                self._game_state = "WHITE_WON"
                            else:
                                self._game_state = "BLACK_WON"
                        self._white_turn = not self._white_turn
                        return self.execute_move(mov_from, mov_to, moving_piece, self._board)

            # Check if moving piece is a bishop
            elif moving_piece.get_letter() == 'b':
                # If bishop is not moving an equal number of horizontal and vertical spaces return false
                if (int(mov_to[1]) - int(mov_from[1]) != self._letter_dictionary[mov_to[0]] - self._letter_dictionary[mov_from[0]]) and \
                    (int(mov_to[1]) - int(mov_from[1]) != -(self._letter_dictionary[mov_to[0]] - self._letter_dictionary[mov_from[0]])):
                    return False
                # If bishop is moving to the right
                if self._letter_dictionary[mov_to[0]] - self._letter_dictionary[mov_from[0]] > 0:
                    hor_movement = 1
                    hor_index = self._letter_dictionary[mov_from[0]] + 1
                # If bishop is moving to the left
                else:
                    hor_movement = -1
                    hor_index = self._letter_dictionary[mov_from[0]] - 1
                # If bishop is moving forward
                if int(mov_to[1]) - int(mov_from[1]) < 0:
                    ver_movement = 1
                    ver_index = self._num_dictionary[mov_from[1]] + 1
                    # Loop to determine if there are any intermediate pieces of concern
                    while ver_index > self._num_dictionary[mov_to[1]] + 1:
                        if self._board[ver_index][hor_index] != ' ':
                            return False
                        hor_index += hor_movement
                        ver_index += ver_movement
                # If bishop is moving backwards
                else:
                    ver_movement = -1
                    ver_index = self._num_dictionary[mov_from[1]] - 1
                    # Loop to determine if there are any intermediate pieces of concern
                    while ver_index < self._num_dictionary[mov_to[1]] - 1:
                        if self._board[ver_index][hor_index] != ' ':
                            return False
                        hor_index += hor_movement
                        ver_index += ver_movement
                # If bishop is attempting to occupy an empty space, execute move
                if mov_to_space == ' ':
                    self._white_turn = not self._white_turn
                    return self.execute_move(mov_from, mov_to, moving_piece, self._board)
                # If bishop is tyring to capture a piece
                else:
                    # If bishop is trying to capture a piece of their own return false
                    if mov_to_space.get_color() == moving_piece.get_color():
                        return False
                    else:
                        # Check for win conditions
                        if mov_to_space.get_letter() == "k":
                            if moving_piece.get_color() == "white":
                                self._game_state = "WHITE_WON"
                            else:
                                self._game_state = "BLACK_WON"
                        # Execute move
                        self._white_turn = not self._white_turn
                        return self.execute_move(mov_from, mov_to, moving_piece, self._board)

            # Check if moving piece is a queen
            elif moving_piece.get_letter() == 'q':
                # If queen is not moving an equal number of horizontal and vertical spaces, and they are not making a legal
                # horizontal only or vertical only movement, return false
                if ((int(mov_to[1]) - int(mov_from[1]) != self._letter_dictionary[mov_to[0]] - self._letter_dictionary[mov_from[0]]) and
                    (int(mov_to[1]) - int(mov_from[1]) != -(self._letter_dictionary[mov_to[0]] - self._letter_dictionary[mov_from[0]]))) and \
                        (mov_to[1] != mov_from[1] and mov_to[0] != mov_from[0]):
                    return False
                # If the queen is moving diagonally
                elif (int(mov_to[1]) - int(mov_from[1]) == self._letter_dictionary[mov_to[0]] - self._letter_dictionary[mov_from[0]]) or \
                        (int(mov_to[1]) - int(mov_from[1]) == -(self._letter_dictionary[mov_to[0]] - self._letter_dictionary[mov_from[0]])):
                    # If queen is moving to the right
                    if self._letter_dictionary[mov_to[0]] - self._letter_dictionary[mov_from[0]] > 0:
                        hor_movement = 1
                        hor_index = self._letter_dictionary[mov_from[0]] + 1
                    # If queen is moving to the left
                    else:
                        hor_movement = -1
                        hor_index = self._letter_dictionary[mov_from[0]] - 1
                        # If bishop is moving forward
                        if int(mov_to[1]) - int(mov_from[1]) < 0:
                            ver_movement = 1
                            ver_index = self._num_dictionary[mov_from[1]] + 1
                            # Loop to determine if there are any intermediate pieces of concern
                            while ver_index > self._num_dictionary[mov_to[1]] + 1:
                                if self._board[ver_index][hor_index] != ' ':
                                    return False
                                hor_index += hor_movement
                                ver_index += ver_movement
                        # If bishop is moving backwards
                        else:
                            ver_movement = -1
                            ver_index = self._num_dictionary[mov_from[1]] - 1
                            # Loop to determine if there are any intermediate pieces of concern
                            while ver_index < self._num_dictionary[mov_to[1]] - 1:
                                if self._board[ver_index][hor_index] != ' ':
                                    return False
                                hor_index += hor_movement
                                ver_index += ver_movement
                    # If queen is attempting to occupy an empty space, execute move
                    if mov_to_space == ' ':
                        self._white_turn = not self._white_turn
                        return self.execute_move(mov_from, mov_to, moving_piece, self._board)
                    # If queen is tyring to capture a piece
                    else:
                        # If queen is trying to capture a piece of their own return false
                        if mov_to_space.get_color() == moving_piece.get_color():
                            return False
                        else:
                            # Check for win conditions
                            if mov_to_space.get_letter() == "k":
                                if moving_piece.get_color() == "white":
                                    self._game_state = "WHITE_WON"
                                else:
                                    self._game_state = "BLACK_WON"
                            # Execute move
                            self._white_turn = not self._white_turn
                            return self.execute_move(mov_from, mov_to, moving_piece, self._board)
                # If queen is attempting a vertical or horizontal only move
                else:
                    # If the queen is attempting to capture a piece of its own color
                    if mov_to_space != ' ' and mov_to_space.get_color() == moving_piece.get_color():
                        return False
                        # If the queen is attempting horizontal movement without vertical movement
                    elif mov_to[1] == mov_from[1]:
                        # If queen is moving left
                        second_range = self._letter_dictionary[mov_to[0]]
                        stable_index = self._num_dictionary[mov_to[1]]
                        if self._letter_dictionary[mov_to[0]] < self._letter_dictionary[mov_from[0]]:
                            first_range = self._letter_dictionary[mov_from[0]] - 1
                            back_or_forward = -1
                        # If rook is moving right
                        else:
                            first_range = self._letter_dictionary[mov_from[0]] + 1
                            back_or_forward = 1
                        # Check to see if any intermediate spaces are occupied, if so return False
                        for index in range(first_range, second_range, back_or_forward):
                            if self._board[stable_index][index] != ' ':
                                return False
                    # If the queen is attempting vertical movement without horizontal movement
                    else:
                        second_range = self._num_dictionary[mov_to[1]]
                        stable_index = self._letter_dictionary[mov_to[0]]
                        # If the queen is attempting to move forward
                        if int(mov_from[1]) > int(mov_to[1]):
                            first_range = self._num_dictionary[mov_from[1]] + 1
                            back_or_forward = -1
                        # If the queen is attempting to move backwards
                        else:
                            first_range = self._num_dictionary[mov_from[1]] - 1
                            back_or_forward = 1
                        for index in range(first_range, second_range, back_or_forward):
                            if self._board[index][stable_index] != ' ':
                                return False
                    # If no intermediate spaces are occupied, movement is legal, update accordingly
                    if mov_to_space != ' ':
                        # Check for win conditions
                        if mov_to_space.get_letter() == "k":
                            if moving_piece.get_color() == "white":
                                self._game_state = "WHITE_WON"
                            else:
                                self._game_state = "BLACK_WON"
                    self._white_turn = not self._white_turn
                    return self.execute_move(mov_from, mov_to, moving_piece, self._board)


            # Check if moving piece is a king
            else:
                # If the king is attempting to move more than one space, diagonal inclusive, return false
                if int(mov_to[1]) - int(mov_from[1]) > 1 or int(mov_to[1]) - int(mov_from[1]) < -1 or \
                    self._letter_dictionary[mov_to[0]] - self._letter_dictionary[mov_from[0]] > 1 or \
                    self._letter_dictionary[mov_to[0]] - self._letter_dictionary[mov_from[0]] < -1:
                    return False
                else:
                    # If king is attempting to capture its own teammate, return false
                    if mov_to_space != ' ':
                        if mov_to_space.get_color() == moving_piece.get_color():
                            return False
                        # Check for win condition
                        if mov_to_space.get_letter() == 'k':
                            if moving_piece.get_color() == "white":
                                self._game_state = "WHITE_WON"
                            else:
                                self._game_state = "BLACK_WON"
                    # Check for win conditions
                    if mov_to == "d4" or mov_to == "d5" or mov_to == "e4" or mov_to == "e5":
                        if moving_piece.get_color() == "white":
                            self._game_state = "WHITE_WON"
                        else:
                            self._game_state = "BLACK_WON"
                    # Execute movement
                    self._white_turn = not self._white_turn
                    return self.execute_move(mov_from, mov_to, moving_piece, self._board)


class ChessPiece:
    """
    This class creates a chess piece with several initialized data members. There is a setter for the
    get_board() method in ChessVar, getters for each data member, and a setter for max vertical movement
    related specifically to pawns and their first move. This class on its own does not accomplish much,
    but provides an inheritance template for commonalities of various chess pieces' specific attributes.
    """

    def __init__(self, letter, max_hor_move, max_ver_move, color):
        """
        This initializes letter, max horizontal move, and max vertical move variables. This class is not
        intended to ever be called directly, rather it is intended to provide an inheritance template
        for other pieces.
        """

        self._letter = letter
        self._max_hor_move = max_hor_move
        self._max_ver_move = max_ver_move
        self._color = color

    def set_board_letter(self):
        """
        This method is specifically for the get_board() method in ChessVar as it provides a method
        to replicate the board state without modifying the _board variable in ChessVar.
        """

        if self._color == "white":
            return self._letter
        else:
            return self._letter.upper()

    def get_letter(self):
        """This is a getter for a ChessPiece's letter data member."""

        return self._letter

    def get_color(self):
        """This is a getter for a ChessPiece's color data member."""

        return self._color

    def get_max_ver_move(self):
        """This is a getter for a ChessPiece's max_ver_move data member."""

        return self._max_ver_move

    def get_max_hor_move(self):
        """This is a getter for a ChessPiece's max_hor_move data member."""

        return self._max_hor_move

    def set_max_ver_move(self, val):
        """This is a setter for a ChessPiece's max_ver_move data member, specifically exists for Pawns."""

        self._max_ver_move = val


class Pawn(ChessPiece):
    """This class allows the user to create a Pawn object, inheriting the ChessPiece class."""

    def __init__(self, color):
        """This initializes a pawn object with letter, color, max_hor_move, and max_ver_move data members."""

        self._letter = 'p'
        self._color = color
        self._max_hor_move = 1
        self._max_ver_move = 2


class Rook(ChessPiece):
    """This class allows the user to create a Rook object, inheriting the ChessPiece class."""

    def __init__(self, color):
        """This initializes a rook object with letter, color, max_hor_move, and max_ver_move data members."""
        self._color = color
        self._letter = 'r'
        self._max_hor_move = 7
        self._max_ver_move = 7


class Knight(ChessPiece):
    """This class allows the user to create a Knight object, inheriting the ChessPiece class."""

    def __init__(self, color):
        """This initializes a knight object with letter, color, max_hor_move, and max_ver_move data members."""

        self._color = color
        self._letter = 'n'
        self._max_hor_move = 2
        self._max_ver_move = 2


class Bishop(ChessPiece):
    """This class allows the user to create a Bishop object, inheriting the ChessPiece class."""

    def __init__(self, color):
        """This initializes a bishop object with letter, color, max_hor_move, and max_ver_move data members."""

        self._color = color
        self._letter = 'b'
        self._max_hor_move = 7
        self._max_ver_move = 7


class Queen(ChessPiece):
    """This class allows the user to create a Queen object, inheriting the ChessPiece class."""

    def __init__(self, color):
        """This initializes a queen object with letter, color, max_hor_move, and max_ver_move data members."""

        self._color = color
        self._letter = 'q'
        self._max_hor_move = 7
        self._max_ver_move = 7


class King(ChessPiece):
    """This class allows the user to create a King object, inheriting the ChessPiece class."""

    def __init__(self, color):
        """This initializes a king object with letter, color, max_hor_move, and max_ver_move data members."""

        self._color = color
        self._letter = 'k'
        self._max_hor_move = 1
        self._max_ver_move = 1

game = ChessVar()
print(game.make_move('d2', 'd4'))
print(game.make_move('g7', 'g5'))
print(game.make_move('c1', 'g5'))
print(game.make_move('e7', 'e6'))
print(game.make_move('g5', 'd8'))
print(game.get_board())

