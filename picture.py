"""Draws LED Crazy Eights: a table with cards of light."""
import pygame

from cards import SUIT_NAMES, SUITS, CardPanel
from panel import BLACK, RED, WHITE, YELLOW


class Board(CardPanel):
    CASE, TRIM = (60, 40, 74), (214, 150, 240)

    def middle(self, surface, top, suit, stock, way, naming) -> None:
        """The stock, the top card, and the suit that counts now."""
        y = 300
        self.card(surface, (330, y, 110, 158), None, key=pygame.K_d)
        self.text(surface, f"STOCK {stock}", (385, y + 178), 20)
        self.card(surface, (480, y, 110, 158), top)
        self.text(surface, "TOP", (535, y + 178), 20)
        for i, one in enumerate(SUITS):
            box = pygame.Rect(650 + i * 76, y + 40, 66, 76)
            now = one == (naming or suit)
            pygame.draw.rect(surface, YELLOW if naming and now else
                             WHITE if now else (60, 62, 74), box,
                             4 if now else 2, border_radius=8)
            color = self.suit_color(one)
            self.pip(surface, one, box.center, 22 if now else 12,
                     color if now else tuple(c // 3 for c in color))
            self.hot.append((box, getattr(
                pygame, f"K_{SUIT_NAMES[one][0]}")))
        self.text(surface, "NAME A SUIT" if naming else "SUIT",
                  (798, y + 20), 20, YELLOW if naming else WHITE)
        if way:
            self.text(surface, "TURNS: >>>" if way > 0 else "TURNS: <<<",
                      (798, y + 146), 20)


def draw_icon(big: pygame.Surface) -> None:
    pygame.draw.rect(big, (92, 56, 116), (0, 0, 1024, 1024),
                     border_radius=180)
    pygame.draw.rect(big, BLACK, (90, 90, 844, 844), border_radius=80)
    board = Board()
    board.brightness = "bright"
    board.segments(big, 350, 220, "8", 270, RED)
