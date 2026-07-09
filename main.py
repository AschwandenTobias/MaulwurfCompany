import gamelogic as gl
import levels as levels

def main():
    board = gl.Board(0)
    levels.add_vertices(board, 0)
    levels.add_board_edges(board)
    print(board)
    player_names = ["Tobi", "Anna", "Bettina", "Ireos"]
    game = gl.Game(board, len(player_names), player_names)
    #board.print_vertices_edges()
    game.deploy_moles()
    while True:
        game.input_move()

if __name__=="__main__":
    main()