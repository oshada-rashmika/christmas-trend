"""Validate application configuration."""

from christmas_trend.config import FPS, HEIGHT, WIDTH


def test_resolution():
    assert WIDTH > 0
    assert HEIGHT > 0


def test_aspect_ratio():
    assert WIDTH * 16 == HEIGHT * 9


def test_frame_rate():
    assert FPS == 60
