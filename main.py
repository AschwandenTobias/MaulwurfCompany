import gamelogic as gl

def main():
    board = gl.Board(0)
    for i in range(61):
        if i in [1, 10, 14, 18, 20, 25, 30, 35, 40, 45, 46, 49, 58]:
            board.add_vertex(i, True, False)
        else:
            board.add_vertex(i, False, False)
    for i in range(len(board.vertices) - 1):
        if i not in [4, 10, 17, 25, 34, 42, 49, 55]:
            board.add_edge(i, i+ 1, 1)
        
    print(board)
    board.print_vertices_edges()

if __name__=="__main__":
    main()