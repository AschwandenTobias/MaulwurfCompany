DIRECTIONS = [0, 1, 2, 3, 4, 5, 6]

class Game:
    def __init__(self, board, players):
        self.board = board
        self.players = players
        # This is the ID of the current player
        self.current_player = 0

class BoardGraph:
    def __init__(self):
        self.vertices = {}
    def add_vertex(self):
        pass
    def add_edge(self):
        pass
    def __str__(self):
        str = ""
        for vertices in self.vertices:
            str += "1"
        return str

class Vertex:
    def __init__(self, vertex_id, is_hole):
        self.id = vertex_id
        self.is_hole = is_hole

class Player:
    def __init__(self, name):
        self.name = name