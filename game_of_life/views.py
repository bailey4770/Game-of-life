import curses
from time import sleep

from game_of_life.grid import LifeGrid

__all__ = ["CursesView"]

class CursesView:
    def __init__(self, pattern, gen=10, frame_rate=7, bbox=(0,0,30,30)):
        self.pattern = pattern
        self.gen = gen
        self.frame_rate = frame_rate
        self.bbox = bbox

    def show(self):
        curses.wrapper(self._draw)

    # leading underscore shows that this function is an internal helper, not a public function
    # internal helpers are never meant to be called directly (from outside the class). Here, call .show() instead
    def _draw(self, screen):
        """Helper function that draws the given pattern"""
        current_grid = LifeGrid(self.pattern)
        curses.curs_set(0)  # sets the curser as invisible
        screen.clear()

        try:
            screen.addstr(0, 0, current_grid.as_string(self.bbox))
        except curses.error:
            raise ValueError(
                f"Error: terminal too small for pattern '{self.pattern.name}'"
            )

        for i in range(self.gen):
            current_grid.evolve()
            screen.addstr(0, 0, current_grid.as_string(self.bbox))
            screen.refresh()
            sleep(1 / self.frame_rate)