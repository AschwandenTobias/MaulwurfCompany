import gamelogic as gl
import levels as levels

def main():
    board = gl.Board(0)
    levels.add_vertices(board, 0)
    levels.add_board_edges(board)
    print(board)
    players = [gl.Player("Tobi", 0), gl.Player("Anna", 1), gl.Player("Bettina", 2), gl.Player("Ireos", 3)]
    game = gl.Game(board, 2, players)
    #board.print_vertices_edges()

if __name__=="__main__":
    main()