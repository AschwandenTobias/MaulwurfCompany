# Direction 0 is above right
import random

# TODO: Refactor a bit such that the game takes human and computer players into account.
DIRECTIONS = [0, 1, 2, 3, 4, 5]

OPPOSITE = {0: 3,
            1: 4,
            2: 5,
            3: 0,
            4: 1,
            5: 2}

class Game:
    def __init__(self, board, number_of_players, player_names):
        self.board = board
        self.number_of_players = number_of_players
        self.players = []
        for i in range(len(player_names)):
            self.players.append(Player(player_names[i], i))
        # This is the ID of the player whose turn it is.
        self.current_player = 1
        if number_of_players == 2:
            self.number_of_moles = 10
        elif number_of_players == 3:
            self.number_of_moles = 7
        else:
            self.number_of_moles = 6

    def deploy_moles(self):
        """
        Method to deploy all moles on the field
        """
        total_moles = len(self.players) * self.number_of_moles
        #print(f"len(players): {len(self.players)}. Number of moles: {self.number_of_moles}")
        #print(f"Total moles: {total_moles}")
        for i in range(total_moles):
            move = int(input(f"Its players: {self.current_player} turn. You can still place: {self.number_of_moles - (i // self.number_of_players)} moles. Enter the vertice where you wanna play your mole in the following format: ID_vertice: \n"))
            while not self.check_if_vertice_empty(move):
                move = int(input(f"Mole cannot be placed there. Choose another ID to place your mole: \n"))
            self.place_mole(move, self.current_player)
            self.current_player = (self.current_player % self.number_of_players) + 1
            print(self.board)
            
    def place_mole(self, vertice_id, player_id):
        """
        Actually places a mole on the correct spot.
        """
        self.board.vertices[vertice_id].is_occupied = player_id

    def check_if_vertice_empty(self, move):
        """
        Checks, if a vertice it empty and a mole can be placed there.
        """
        if self.board.vertices[move].is_occupied == 0 and self.board.vertices[move].is_hole == False:
            return True
        return False
    
    def get_new_hand(self):
        """
        Gives the current player a new set of cards
        """
        self.players[self.current_player].cards = [1, 2, 2, 3, 3, 4]

    def get_move_card(self):
        """
        Gets a random card from the current_player and deletes that card from his hand. Reshuffles also if hand is empty.
        """
        if not self.players[self.current_player].cards:
            self.get_new_hand()
        random_card = random.choice(self.players[self.current_player].cards)
        #print(self.players[self.current_player].cards)
        self.players[self.current_player].cards.remove(random_card)
        #print(self.players[self.current_player].cards)
        return random_card
    
    def undo_move(self, card):
        """
        This just appends the card back to the players hand, doesn't really undo a move from a mole.
        """
        self.players[self.current_player].cards.append(card)

    def input_move(self):
        random_card = self.get_move_card()
        while True:
            #print(random_card)
            move = input(f"\nYou drew a {random_card}. Enter the move you wanna play in the following format: ID_from ID_to:\n")
            parsed_move = self.input_parser(move)
            if not self.is_move_valid(parsed_move):
                #self.undo_move(random_card)
                continue
            else:
                return parsed_move
            
    def input_parser(self, move):
        """
        TODO: Implement: Parser a input move into internal move representation.
        """
        if len(move) < 3 or len(move) > 5:
            print("Move was too short or too long")
            return None
        move_from, move_to = move.split()
        return (int(move_from), int(move_to))
    
    def is_move_valid(self, move):
        """
        TODO: Implement actual move legality check.
        - First check, if own mole is on move_from
        - Then iterate in board in moveDirection until moveLenght, checking, if each vertex is free.
        Checks if a move is legal
        """
        #print(f"In is move valid. Move: {move}")
        if move is None:
            return("Move not valid")
        move_from, move_to = move
        if move_from < 0 or move_to < 0:
            print("move was negative")
            return False
        if move_from > 60 or move_to > 60:
            print(f"Move was too big")
            return False

        print(f"Move was legal")
        return True

class Board:
    def __init__(self, level):
        self.vertices = []
        self.level = level
    def add_vertex(self, vertex_id, is_hole, is_double_move):
        vertex = Vertex(vertex_id, is_hole, is_double_move)
        self.vertices.append(vertex)
    def add_edge(self, vertex_id_from, vertex_id_to, direction):
        opposite_direction = OPPOSITE[direction]
        self.vertices[vertex_id_from].neighbors[direction] = vertex_id_to
        self.vertices[vertex_id_to].neighbors[opposite_direction] = vertex_id_from
    def print_vertices_edges(self):
        vertices_edges = ""
        for i, vertex in enumerate(self.vertices):
            vertices_edges += f"{vertex.id}: Neighbor number: {len(vertex.neighbors)}, {vertex.neighbors} "
            #if i % 5 == 0:
            #    vertices_edges += "\n"
            vertices_edges += "\n"
        print(vertices_edges)
    def transform_board(self):
        """
        TODO: Implement. This function should transform the board by some angle, since all boards can be placed in all 6 directions.
        """
        pass
    def __str__(self):
        """
        Prints the board.
        """
        board_as_string = ""
        for i, vertex in enumerate(self.vertices):
            if i in [5, 11, 18, 26, 35, 43, 50, 56]:
                board_as_string += "\n"
            if i == 0:
                board_as_string += " " * 6
            elif i == 5:
                board_as_string += " " * 5
            elif i == 11:
                board_as_string += " " * 3
            elif i == 18:
                board_as_string += " " * 2
            elif i == 35:
                board_as_string += " " * 2
            elif i == 43:
                board_as_string += " " * 3
            elif i == 50:
                board_as_string += " " * 5
            elif i == 56:
                board_as_string += " " * 6
            if vertex.is_occupied != 0:
                board_as_string += str(vertex.is_occupied) + "  "
            elif vertex.is_hole:
                board_as_string += "O  "
            elif vertex.is_double_move:
                board_as_string += "M  "
            else:
                board_as_string += "X  "
        board_as_string += "\n\n"
        for i, vertex in enumerate(self.vertices):
            if i in [5, 11, 18, 26, 35, 43, 50, 56]:
                board_as_string += "\n"
            if i == 0:
                board_as_string += " " * 6
            elif i == 5:
                board_as_string += " " * 5
            elif i == 11:
                board_as_string += " " * 3
            elif i == 18:
                board_as_string += " " * 2
            elif i == 35:
                board_as_string += " " * 2
            elif i == 43:
                board_as_string += " " * 3
            elif i == 50:
                board_as_string += " " * 5
            elif i == 56:
                board_as_string += " " * 6
            if i < 10:
                board_as_string += " "
            board_as_string += f"{vertex.id} "
        return board_as_string

class Vertex:
    def __init__(self, vertex_id, is_hole, is_double_move):
        self.id = vertex_id
        self.is_hole = is_hole
        self.is_double_move = is_double_move
        # 0 means not occupied, else its players ID
        self.is_occupied = 0
        # This stores the ID's of all neighboring vertices and their direction
        self.neighbors = {}
class Player:
    def __init__(self, name, id):
        self.name = name
        self.id = id
        self.cards = [1, 2, 2, 3, 3, 4]
