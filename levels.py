RIGHT = 1
DOWN_RIGHT = 2
DOWN_LEFT = 3

def add_vertices(board, level):
    holes_level_0 = [1, 10, 14, 18, 20, 25, 30, 35, 40, 45, 46, 49, 58]
    for i in range(61):
        if level == 0:
            if i in holes_level_0:
                board.add_vertex(i, True, False)
            else:
                board.add_vertex(i, False, False)

def get_row_starts(row_lengths):
    row_starts = []
    current = 0

    for length in row_lengths:
        row_starts.append(current)
        current += length

    return row_starts

# Tried it on my own, failed a little, chattyboi fixed/reworked it
def add_board_edges(board):
    row_lengths = [5, 6, 7, 8, 9, 8, 7, 6, 5]
    row_starts = get_row_starts(row_lengths)

    # Horizontal edges
    for row in range(len(row_lengths)):
        row_start = row_starts[row]
        row_length = row_lengths[row]

        for col in range(row_length - 1):
            current_id = row_start + col
            right_id = row_start + col + 1

            board.add_edge(current_id, right_id, RIGHT)

    # Diagonal edges
    for row in range(len(row_lengths) - 1):
        current_length = row_lengths[row]
        next_length = row_lengths[row + 1]

        current_start = row_starts[row]
        next_start = row_starts[row + 1]

        # Top half: next row is wider
        if next_length > current_length:
            for col in range(current_length):
                current_id = current_start + col

                down_left_id = next_start + col
                down_right_id = next_start + col + 1

                board.add_edge(current_id, down_left_id, DOWN_LEFT)
                board.add_edge(current_id, down_right_id, DOWN_RIGHT)

        # Bottom half: next row is shorter
        else:
            for col in range(current_length):
                current_id = current_start + col

                if col > 0:
                    down_left_id = next_start + col - 1
                    board.add_edge(current_id, down_left_id, DOWN_LEFT)

                if col < next_length:
                    down_right_id = next_start + col
                    board.add_edge(current_id, down_right_id, DOWN_RIGHT)