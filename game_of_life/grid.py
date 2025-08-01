import collections

ALIVE = "♥"
DEAD = "‧"

class LifeGrid:
    def __init__(self, pattern):
        self.pattern = pattern

    def evolve(self):
        # define delta coords for neighbours
        neighbours = (
            (-1, -1),  # Above left
            (-1, 0),  # Above
            (-1, 1),  # Above right
            (0, -1),  # Left
            (0, 1),  # Right
            (1, -1),  # Below left
            (1, 0),  # Below
            (1, 1),  # Below right
        )

        # the neighbours of alive cells get incremented by one to represent that they are next to 1 more alive cell
        num_neighbours = collections.defaultdict(int)
        for row, col in self.pattern.alive_cells:
            for drow, dcol in neighbours:
                num_neighbours[(row + drow, col + dcol)] += 1

        # find the set of cells with 2 or 3 alive neighbours that are common with the set of alive cells
        stay_alive = {
            cell for cell, num in num_neighbours.items() if num in {2, 3}
        } & self.pattern.alive_cells

        # find the set of cells with 3 alive neighbours and remove those already alive
        come_alive = {
            cell for cell, num in num_neighbours.items() if num == 3
        } - self.pattern.alive_cells

        self.pattern.alive_cells = stay_alive | come_alive  # update with the union (set of all the elements) of both sets

    def as_string(self, bbox):
        start_row, start_col, end_row, end_col = bbox
        display = [self.pattern.name.center(2 * (end_col - start_col))]

        for row in range(start_row, end_row):
            display_row = [
                ALIVE if (row, col) in self.pattern.alive_cells else DEAD
                for col in range(start_col, end_col) 
            ]
            display.append(" ".join(display_row))
        
        return "\n".join(display)

    def __str__(self):
        return (
            f"{self.pattern.name}:\n"
            f"Alive cells -> {sorted(self.pattern.alive_cells)}"
        )