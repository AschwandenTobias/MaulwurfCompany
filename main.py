import gamelogic as gl
import levels as levels

def main():
    board = gl.Board(0)
    levels.add_vertices(board, 0)
    levels.add_board_edges(board)
    print(board)
    #board.print_vertices_edges()

if __name__=="__main__":
    main()