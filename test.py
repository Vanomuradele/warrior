import pytest
import random
from warrior import Warrior


def test_warrior_initialization(self):
    warrior = Warrior("Тестовый воин")

    assert warrior.name == "Тестовый воин"
    assert warrior.health == 100
    assert warrior.armor == 50
    assert warrior.stamina == 100

def test_attack_normal(self):
    warrior = Warrior("Тестовый воин")
    initial_stamina = warrior.stamina

    attack_type = warrior.attack()

    assert attack_type == "normal"
    assert warrior.stamina == initial_stamina - 10

def test_attack_weak(self):
    warrior = Warrior("Тестовый воин")
    warrior.stamina = 5

    attack_type = warrior.attack()

    assert attack_type == "weak"
    assert warrior.stamina == 5

def test_defend_with_armor(self):
    warrior = Warrior("Тестовый воин")
    initial_health = warrior.health
    initial_armor = warrior.armor

    damage_to_health = 10
    damage_to_armor = 20

    armor_loss, health_loss = warrior.defend(damage_to_health, damage_to_armor)

    assert armor_loss == 20
    assert health_loss == 10
    assert warrior.armor == initial_armor - 20
    assert warrior.health == initial_health - 10

def test_defend_more_armor_damage_than_armor(self):
    warrior = Warrior("Тестовый воин")
    warrior.armor = 10
    initial_health = warrior.health

    damage_to_health = 15
    damage_to_armor = 25

    armor_loss, health_loss = warrior.defend(damage_to_health, damage_to_armor)

    assert armor_loss == 10
    assert health_loss == 30
    assert warrior.armor == 0
    assert warrior.health == initial_health - 30

def test_defend_no_armor(self):
    warrior = Warrior("Тестовый воин")
    warrior.armor = 0
    initial_health = warrior.health

    damage_to_health = 20
    damage_to_armor = 15

    armor_loss, health_loss = warrior.defend(damage_to_health, damage_to_armor)

    assert armor_loss == 0
    assert health_loss == 35
    assert warrior.health == initial_health - 35

def test_is_alive_healthy(self):

    warrior = Warrior("Тестовый воин")
    warrior.health = 50

    assert warrior.is_alive() == True