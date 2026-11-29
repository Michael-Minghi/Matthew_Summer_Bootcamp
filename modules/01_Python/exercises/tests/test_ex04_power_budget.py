"""Tests for exercise 4. Run: uv run pytest modules/01_Python/exercises/tests/test_ex04_power_budget.py"""

import pytest

from ex04_power_budget import Device, LedStrip, Microcontroller, PowerBudget, Servo


def test_led_strip_is_a_device():
    strip = LedStrip("strip", pixels=60, brightness=0.5)
    assert isinstance(strip, Device)
    assert strip.voltage == 5.0
    assert strip.current() == pytest.approx(1.8)
    assert strip.power() == pytest.approx(9.0)


def test_led_strip_default_brightness_is_full():
    assert LedStrip("strip", pixels=10).current() == pytest.approx(0.6)


def test_servo():
    assert Servo("arm").current() == pytest.approx(0.7)
    assert Servo("big arm", stall_current=1.2).current() == pytest.approx(1.2)
    assert isinstance(Servo("arm"), Device)


def test_budget_total():
    budget = PowerBudget([Microcontroller(), Servo("a")])
    budget.add(LedStrip("s", pixels=30))
    assert budget.total_current() == pytest.approx(0.05 + 0.7 + 1.8)


def test_budget_starts_empty_and_lists_are_not_shared():
    a, b = PowerBudget(), PowerBudget()
    a.add(Servo("x"))
    assert a.total_current() == pytest.approx(0.7)
    assert b.total_current() == 0


def test_budget_copies_the_list_it_is_given():
    devices = [Microcontroller()]
    budget = PowerBudget(devices)
    budget.add(Servo("x"))
    assert len(devices) == 1


def test_recommended_supply_rounds_up_to_half_amps():
    assert PowerBudget([Microcontroller(), Servo("a")]).recommended_supply() == pytest.approx(1.0)
    # 1.8 A x 1.2 = 2.16 A -> 2.5 A
    assert PowerBudget([LedStrip("s", pixels=30)]).recommended_supply() == pytest.approx(2.5)
