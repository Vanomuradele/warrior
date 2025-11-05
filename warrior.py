import random
class Warrior:
    def __init__(self, name):
        self.name = name
        self.health = 100
        self.armor = 50
        self.stamina = 100

    def attack(self):
        if self.stamina > 10:
            self.stamina -= 10
            return "normal"
        else:
            return "weak"

    def defend(self, damage_to_health, damage_to_armor):
        armor_loss = min(self.armor, damage_to_armor)
        self.armor -= armor_loss
        remaining_damage = damage_to_health + max(0, damage_to_armor - armor_loss)
        self.health -= remaining_damage
        return armor_loss, remaining_damage

    def is_alive(self):
        if self.health > 10:
            return True
        else:
            return False

    def status(self):
        return f"{self.name}: Здоровье = {self.health}, Броня = {self.armor}, Выносливость = {self.stamina}"

def battle():

    warrior1 = Warrior("Орк")
    warrior2 = Warrior("Эльф")
    print("The Battle Begins...")
    print(f"{warrior1.status()} fights with {warrior2.status()}")
    round_number = 1

    while warrior1.is_alive() and warrior2.is_alive():

        print(f"Раунд под номером {round_number}")

        action1 = random.choice(["Атакует", "Защищается"])
        action2 = random.choice(["Атакует", "Защищается"])

        print(f"{warrior1.name} {action1} ")
        print(f"{warrior2.name} {action2} ")

        if action1 == "Атакует" and action2 == "Атакует":

            attack_type1 = warrior1.attack()
            attack_type2 = warrior2.attack()
            if attack_type1 == "weak":
                damage1 = random.randint(0, 10)
                weak_attack1 = True
            else:
                damage1 = random.randint(10, 30)
                weak_attack1 = False
            if attack_type2 == "weak":
                damage2 = random.randint(0, 10)
                weak_attack2 = True
            else:
                damage2 = random.randint(10, 30)
                weak_attack2 = False

            warrior1.health -= damage2
            warrior2.health -= damage1

            print(f"Оба атакуют {warrior1.name} получает {damage2} урона, {warrior2.name} получает {damage1}")

            if weak_attack1 == True:
                print(f"{warrior1.name} атакует слабо из-за нехватки выносливости!")
            if weak_attack2 == True:
                print(f"{warrior2.name} атакует слабо из-за нехватки выносливости!")

        elif action1 == "Атакует" and action2 == "Защищается":

            attack_type = warrior1.attack()
            if attack_type == "weak":
                base_damage = random.randint(0, 10)
                weak_attack = True
            else:
                base_damage = random.randint(10, 30)
                weak_attack = False

            if warrior2.armor > 0:
                damage_health = random.randint(0, min(20, base_damage))
                damage_armor = random.randint(0, min(10, base_damage))
                armor_loss, health_loss = warrior2.defend(damage_health, damage_armor)

                print(f"{warrior1.name} атакует, {warrior2.name} защищается! Потеря брони {armor_loss}, потеря здоровья {health_loss}")
            else:
                damage = base_damage
                warrior2.health -= damage
                print(f"{warrior1.name} атакует, {warrior2.name} защищается! Броня закончилась, потеря здоровья {damage}")

            if weak_attack == True:
                print(f"{warrior1.name} атакует слабо из-за нехватки выносливости!")

        elif action1 == "Защищается" and action2 == "Атакует":

            attack_type = warrior2.attack()
            if attack_type == "weak":
                base_damage = random.randint(0, 10)
                weak_attack = True
            else:
                base_damage = random.randint(10, 30)
                weak_attack = False

            if warrior2.armor > 0:
                damage_health = random.randint(0, min(20, base_damage))
                damage_armor = random.randint(0, min(10, base_damage))
                armor_loss, health_loss = warrior1.defend(damage_health, damage_armor)

                print(f"{warrior2.name} атакует, {warrior1.name} защищается! Потеря брони {armor_loss}, потеря здоровья {health_loss}")
            else:

                damage = base_damage
                warrior2.health -= damage
                print(f"{warrior2.name} атакует, {warrior1.name} защищается! Броня закончилась, потеря здоровья {damage}")
            if weak_attack == True:
                print(f"{warrior2.name} атакует слабо из-за нехватки выносливости!")
        else:
            print("Оба защищаются - урона нет!")

        print(warrior1.status())
        print(warrior2.status())
        print()
        round_number += 1

    if warrior1.is_alive():
        winner = warrior1
        loser = warrior2
    else:
        winner = warrior2
        loser = warrior1

    print("Битва Завершена!")
    print(f"{winner.name} побеждает!")
    print(f"{loser.name} повержен, у него осталось {loser.health} здоровья")

    while True:

        decision = input("Что сделать с поверженным воином? (убить/пощадить): ").lower().strip()

        if decision in ["убить", "death", "kill", "смерть", "у", "k"]:
            print(f"По вашему велению {loser.name} был жестоко казнен! Никакого милосердия!")
            break
        elif decision in ["пощадить", "пощада", "spare", "милосердие", "п", "s"]:
            print(f"По вашему велению {loser.name} был помилован! Да здравствует милосердный император!")
            break
        else:
            print("Неверный ввод! Введите 'убить' или 'пощадить'")

battle()