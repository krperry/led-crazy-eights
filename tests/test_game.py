"""The rules of Crazy Eights, the computer's play, and the table."""
import random

import pygame
import pytest
from helpers import heard, make_app, run_for

from cardplay import BETWEEN
from cards import card, cards
from game import (DRAWN, EIGHT, NAME, PLAY, Eights, Rules, points)
from main import App
from players import OVER


def ready(mine, theirs, top="5H", deck="", third="", **how):
    """A game where player 1 must do something."""
    names = ("A", "B", "C")[:3 if third else 2]
    game = Eights(names, range(len(names)), 1, rules=Rules(**how))
    game.hands = [cards(mine), cards(theirs)] + (
        [cards(third)] if third else [])
    game.pile, game.suit = cards(top), card(top.split()[-1]).suit
    game.deck = cards(deck)
    game.turn(0)
    game.take_events()
    return game


def everything(game):
    return [c for h in (*game.hands, game.pile, game.deck) for c in h]


@pytest.mark.parametrize("count, each", ((2, 7), (3, 5), (4, 5), (6, 5)))
def test_the_deal(count, each):
    for seed in range(30):
        game = Eights("ABCDEF"[:count], range(count), seed)
        assert [len(h) for h in game.hands] == [each] * count
        assert game.top.rank != EIGHT            # never starts with one
        assert len(set(everything(game))) == 52


def test_what_fits():
    game = ready("5S 9H 9S 8C 2D", "KH KS")
    assert game.playable(0) == cards("5S 9H 8C")
    assert not game.play(card("9S")) and not game.play(card("KH"))
    assert game.play(card("5S")) and game.suit == "S" and game.actor == 1


def test_an_eight_names_a_suit():
    game = ready("8C 2D", "8S KS KD")
    game.play(card("8C"))
    assert game.state == NAME and game.actor == 0
    assert not game.play(card("2D")) and not game.name("X")
    assert game.name("D") and game.state == PLAY and game.actor == 1
    assert game.playable(1) == cards("8S KD")    # the rank does not count
    game.play(card("8S"))
    game.name("H")
    assert game.playable(0) == []


def test_drawing():
    game = ready("2D", "KS", deck="3C 7S 9H")
    game.draw()
    assert game.state == DRAWN and game.playable(0) == cards("9H")
    assert not game.draw() and not game.play(card("2D"))
    assert game.skip() and game.actor == 1
    game.draw()                                  # the 7 of spades: no
    assert game.state == PLAY and game.actor == 0
    game = ready("2D", "KS", deck="9H 3C 7S", draw_until=True)
    game.draw()
    game.draw()
    assert game.actor == 0 and game.state == PLAY
    game.draw()
    assert game.state == DRAWN


def test_the_pile_is_used_again():
    game = ready("2D", "KS", top="9C 9D 4C 5H")
    game.draw()
    assert game.top == card("5H") and len(game.pile) == 1
    assert len(game.deck) == 2 and len(game.hands[0]) == 2


def test_a_blocked_hand():
    game = ready("2D", "KS")
    game.draw()
    assert game.passes == 1 and game.actor == 1
    game.draw()
    assert game.state == BETWEEN and game.scores == [8, 0]
    game = ready("KD", "KS")                     # both hold 10
    game.draw()
    game.draw()
    assert game.scores == [0, 0]


def test_the_score():
    assert points(cards("8S KS 10D AS 5C")) == 50 + 10 + 10 + 1 + 5
    game = ready("5S", "8S KS", third="AS 5C")
    game.play(card("5S"))
    assert game.state == BETWEEN and game.scores == [66, 0, 0]
    game = ready("8C", "8S KS")                  # an eight can be the last
    game.scores[0] = 50
    game.play(card("8C"))
    assert game.state == OVER and game.scores[0] == 110


def test_busy_cards():
    how = {"actions": True}
    game = ready("2H 3H", "KS", third="KD", deck="6S 7S 9S", **how)
    game.play(card("2H"))
    assert len(game.hands[1]) == 3 and game.actor == 2
    game = ready("JH 3H", "KS", third="KD", **how)
    game.play(card("JH"))
    assert game.actor == 2
    game = ready("QH 3H", "KS", third="KD", **how)
    game.play(card("QH"))
    assert game.actor == 2 and game.way == -1
    game = ready("QH 3H", "KS", **how)           # two players: once more
    game.play(card("QH"))
    assert game.actor == 0
    game = ready("QH 3H", "KS")                  # not in the classic game
    game.play(card("QH"))
    assert game.actor == 1 and game.way == 1


@pytest.mark.parametrize("level", (0, 1, 2))
@pytest.mark.parametrize("rules", (Rules(), Rules(50, True, True)))
def test_whole_games_keep_all_cards(level, rules):
    game = Eights("ABCD", (), level, level, 0.01, rules)
    for _ in range(9000):
        if game.state == OVER:
            break
        if game.state == BETWEEN:
            game.go_on()
        game.update(0.03)
        assert len(everything(game)) == 52 == len(set(everything(game)))
    assert game.state == OVER


def test_the_better_player_wins_more():
    won = [0, 0]
    for seed in range(120):
        game = Eights("AB", (), seed, 2, 0.01)
        while game.state not in (BETWEEN, OVER):
            game.level = 2 if game.actor == 0 else 0
            game.wait = 0
            game.step()
        won[game.scores.index(max(game.scores))] += 1
    assert won[0] > won[1]


@pytest.mark.parametrize("level", (1, 2))
def test_the_computer_does_not_look(level):
    found = set()
    for swap in range(4):
        game = ready("KC 3C 7D 9S", "5S 9H 9S 8C KH", deck="AS AC AD 2C 4D")
        game.level = level
        hidden = game.hands[0] + game.deck
        random.Random(swap).shuffle(hidden)
        game.hands[0], game.deck = hidden[:4], hidden[4:]
        game.turn(1)
        game.choose(1)
        found.add(game.top)
    assert len(found) == 1


# ---- at the table --------------------------------------------------------
@pytest.fixture
def app(tmp_path):
    app = make_app(tmp_path)
    app.welcoming = False
    return app


@pytest.mark.parametrize("line", [*App.PLAYS])
def test_every_game_starts_asks_and_draws(app, line):
    app.actions()[line]()
    run_for(app, 3, 0.05)
    for key in app.now.questions():
        app.key(key)
        assert len(app.spoken[-1]) > 4
    app.draw()
    app.key(pygame.K_ESCAPE)
    app.key(pygame.K_ESCAPE)
    assert app.page == "game" and app.count_in <= 0


def wait(app):
    for _ in range(3000):
        app.update(0.05)
        if not app.game.moving and not app.pending and (
                app.game.human_turn or app.game.state in (BETWEEN, OVER)):
            return
    pytest.fail("still moving")


@pytest.mark.parametrize("line", ("Crazy Eights", "Busy Eights"))
def test_a_hand_by_ear_and_no_secrets(app, line):
    app.start_play(line, 6)
    g, known = app.game, set()
    for _ in range(200):
        wait(app)
        known |= {*g.hands[0], *g.pile}
        if g.state in (BETWEEN, OVER):
            break
        for key in app.now.questions():
            app.key(key)
        told = " ".join(app.spoken)
        hidden = {c for h in g.hands[1:] for c in h} | set(g.deck)
        assert not [c for c in hidden - known if c.name in told]
        app.draw()
        if g.state == NAME:
            app.key(pygame.K_d)
            assert app.spoken[-1] == "diamonds. Enter."
            app.key(pygame.K_RETURN)
            assert g.suit == "D" or g.state != NAME
        elif app.now.legal():
            app.now.at = app.now.hand().index(app.now.legal()[0])
            app.key(pygame.K_RETURN)
        else:
            app.key(pygame.K_d)
    else:
        pytest.fail("it never ended")
    assert "Press Enter" in app.spoken[-1]
    app.draw()


def test_a_card_that_does_not_fit(app):
    app.start_play("Crazy Eights", 6)
    wait(app)
    g = app.game
    g.hands[0], g.pile, g.suit = cards("2D 3S"), cards("KH"), "H"
    app.key(pygame.K_RETURN)
    assert "does not fit" in app.spoken[-1] and heard(app, "refused")
    app.key(pygame.K_l)
    assert "Press D" in app.spoken[-1]


def test_two_players_hide_their_cards(app):
    app.set_option("Game type", "extended")
    app.start_play("Eights, two players", 4)
    for _ in range(4):
        wait(app)
        if app.now.covered:
            app.key(pygame.K_h)
            assert "hidden" in app.spoken[-1]
            app.draw()
            app.key(pygame.K_RETURN)
        assert app.now.seat == app.game.actor
        app.key(pygame.K_d)
        app.key(pygame.K_p)
        assert "You got" not in " ".join(app.spoken)


def test_the_options_do_not_change_the_classic_game(app):
    app.chosen.update({"Points to win": "50", "Drawing": "until a card fits"})
    app.start_play("Crazy Eights", 1)
    assert app.game.rules == Rules() and len(app.game.names) == 2


def test_the_drill(app):
    app.start_play("Which cards fit", 3)
    while app.game.state != OVER:
        app.key(pygame.K_y if app.game.fits() else pygame.K_n)
    assert app.game.right == app.game.ROUNDS
