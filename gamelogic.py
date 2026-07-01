# Direction 0 is above left
DIRECTIONS = [0, 1, 2, 3, 4, 5]

OPPOSITE = {0: 3,
            1: 4,
            2: 5,
            3: 0,
            4: 1,
            5: 2}

class Game:
    def __init__(self, board, number_of_players, players):
        self.board = board
        self.number_of_players = number_of_players
        self.players = players
        # This is the ID of the player whose turn it is.
        self.current_player = 0
    def input_move(self):
        pass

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
    def __str__(self):
        """
        TODO: Add that players moles are shown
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
                board_as_string += vertex.is_occupied + "  "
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