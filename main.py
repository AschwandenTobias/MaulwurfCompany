import gamelogic as gl

def main():
    board = gl.Board(0)
    for i in range(61):
        if i in [1, 10, 14, 18, 20, 25, 30, 35, 40, 45, 46, 49, 58]:
            board.add_vertex(i, True, False)
        else:
            board.add_vertex(i, False, False)
    print(board)

if __name__=="__main__":
    main()