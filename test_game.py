"""Headless tests for health, game over, restart and high score."""

import os
import sys

os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
os.environ.setdefault("SDL_AUDIODRIVER", "dummy")
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "src"))

import pygame  # noqa: E402

from main.highscore import load_high_score, save_high_score  # noqa: E402
from main.main import Game, STATE_GAME_OVER, STATE_PLAYING  # noqa: E402
from player.player import Player  # noqa: E402
from enemies.enemy import Enemy  # noqa: E402


def make_game(tmp_path):
    pygame.init()
    screen = pygame.display.set_mode((800, 600))
    return Game(screen=screen, high_score_path=str(tmp_path / "hs.json"))


def test_player_hit_and_invulnerability():
    pygame.init()
    player = Player(800, 600)
    assert player.health == player.max_health
    assert player.take_hit() is True
    assert player.health == player.max_health - 1
    assert player.take_hit() is False  # still invulnerable
    player.update(5.0)
    assert not player.is_invulnerable()
    assert player.take_hit() is True


def test_enemy_ramming_player_costs_a_heart(tmp_path):
    game = make_game(tmp_path)
    enemy = Enemy(game.player.rect.x, game.player.rect.y, screen_width=800)
    enemy.rect.center = game.player.rect.center
    game.enemy_manager.enemies.append(enemy)
    game._check_player_damage()
    assert game.player.health == game.player.max_health - 1
    assert enemy.is_destroyed()


def test_escaped_enemy_costs_a_heart(tmp_path):
    game = make_game(tmp_path)
    enemy = Enemy(100, 700, screen_width=800)
    game.enemy_manager.enemies.append(enemy)
    game.enemy_manager._cleanup_enemies()
    game._check_player_damage()
    assert game.player.health == game.player.max_health - 1


def test_game_over_saves_high_score_and_restart(tmp_path):
    game = make_game(tmp_path)
    game.score = 420
    game.player.health = 0
    game.update(0.016)
    assert game.state == STATE_GAME_OVER
    assert game.new_high_score
    assert load_high_score(game.high_score_path) == 420
    game.draw()  # game over screen renders
    game.reset()
    assert game.state == STATE_PLAYING
    assert game.score == 0
    assert game.player.health == game.player.max_health


def test_high_score_only_goes_up(tmp_path):
    path = str(tmp_path / "hs.json")
    assert load_high_score(path) == 0
    assert save_high_score(100, path) == 100
    assert save_high_score(50, path) == 100
    assert load_high_score(path) == 100
