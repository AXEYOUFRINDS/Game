import random
import copy

class Item:
    def __init__(self, name, value, chance, heal=0, bonus=0):
        self.name = name
        self.value = value
        self.chance = chance
        self.heal = heal
        self.bonus = bonus

    def __repr__(self):
        return self.name

    def healing(self, target):
        target.hp += self.heal
        return target.hp

class Weapon(Item):
    def __init__(self, name, value, chance, damage):
        super().__init__(name, value, chance)
        self.damage = damage

    def __repr__(self):
        return super().__repr__()

class Armor(Item):
    def __init__(self, name, value, chance, shield):
        super().__init__(name, value, chance)
        self.shield = shield

    def __repr__(self):
        return super().__repr__()

class Character:
    def __init__(self, name, damage, hp):
        self.name = name
        self.damage = damage
        self.hp = hp

    def attack(self, target):
        target.hp  -= self.damage
        return target.hp

    def __str__(self):
        return f"Существо: {self.name}. Урон: {self.damage}. Здоровье: {self.hp}"

class Monster(Character):
    def __init__(self, name, damage, hp, chancecrit, crit, EX, drop, moneymin=0, moneymax=0):
        super().__init__(name, damage, hp)
        self.chancecrit = chancecrit
        self.crit = crit
        self.EX = EX
        self.drop = drop
        self.moneymin = moneymin
        self.moneymax = moneymax

    def attack(self, target):
        damage = self.damage
        if random.random() < self.chancecrit:
            damage *= self.crit
        target.shieldsystem(damage)
        return target.hp

    def dropsystem(self):
        result = []
        for item in self.drop:
            if random.random() < item.chance:
                result.append(item)
        return result

    def moneydrop(self):
        return random.randint(self.moneymin, self.moneymax)

    def __str__(self):
        return f"{super().__str__()}. Опыт: {self.EX}. Крит: x{self.crit}. Шанс крита: {self.chancecrit}. Предметы которые могут выпасть: {self.drop}"

class Player(Character):
    def __init__(self, name, hp, chancecrit, crit, inventory, lvl, weapon=None, armor=None, money=0):
        super().__init__(name, 0, hp)
        self.chancecrit = chancecrit
        self.crit = crit
        self.inventory = inventory
        self.lvl = lvl
        self.weapon = weapon
        self.armor = armor
        self.damage = weapon.damage if weapon else 0
        self.money = money

    def shieldsystem(self, damage):
        if self.armor:
            damage *= (1 - self.armor.shield)   
        self.hp = max(0, self.hp - damage)

    def equip(self, item):
        self.weapon = item
    
    def attack(self, target):
        damage = self.weapon.damage if self.weapon else 0
        if random.random() < self.chancecrit:
            damage *= self.crit
        target.hp -= damage
        return target.hp

    def __str__(self):
        return f"{super().__str__()}. Крит: x{self.crit}. Шанс крита: {self.chancecrit}. Предметы в инвентаре: {self.inventory}. Уровень: {self.lvl}."

I1 = Item("Зелье Здоровья", 100, 0.4, 100, 0)
I2 = Item("Зелье Силы", 150, 0.3, 25, 0.2)
I3 = Item("Драконье зелье", 260, 0.1, 360, 0.3)

W1 = Weapon("Меч", 140, 0.7, 40)
W2 = Weapon("Меч Рыцаря", 210, 0.4, 75)
W3 = Weapon("Драконий Меч", 700, 0.2, 230)
W4 = Weapon("Гвардейское Копье", 1000, 0.3, 400)

A1 = Armor("Одеяния Странника", 20, 0.8, 0.1)
A2 = Armor("Броня Рыцаря", 180, 0.5, 0.4)
A3 = Armor("Драконья Броня", 670, 0.3, 0.6)

C1 = Character("Торговец", 1, 45)

M1 = Monster("Зомби", 25, 140, 0.1, 2, 10, [I1, W1, A1], 20, 45)
M2 = Monster("Орк", 75, 530, 0.2, 2, 30, [I1, I2, W1, A1], 50, 100)
M3 = Monster("Оборотень", 45, 650, 0.3, 3, 50, [I1, I2, W2, A2], 90, 140)
M4 = Monster("Охотник за головами", 130, 980, 0.3, 2, 400, [I3, W2, A3], 300, 600)
M5 = Monster("Стражник", 160, 840, 0.2, 2, 300, [I2, I3, W2, A3], 200, 400)
M6 = Monster("Личный гвардеец Дракона", 240, 1400, 0.3, 2, 500, [I3, W4, A3], 400, 700)
M7 = Monster("Дракон", 400, 5000, 0.2, 3, 200, [W3], 3500, 4000)

P1 = Player("Игрок", 1000, 0.2, 2, [I1], 19, W1, A1, 250)

enemy = random.choice([M1, M2, M3, M4, M5, M6, M7])
igrok = P1
personaj = C1

name = input("Введите имя: ")

print(f"\nДобро пожаловать {name}!")

while igrok.hp > 0:
    print(f"\nПеред вами {enemy.name}!")
    print("1. Атаковать")
    print("2. Статы")
    print("3. Статы противника")
    print("4. Использовать зелье")
    print("0. Выйти")

    choice = input("Выберите действие: ")

    if choice == "1":
        igrok.attack(enemy)
        print(f"Вы ударили {enemy.name}! Осталось HP: {enemy.hp}")
        if enemy.hp <= 0:
            loot = enemy.dropsystem()
            igrok.inventory.extend(loot)
            print(f"Победа! Выпало: {loot}")
            enemy = copy.deepcopy(random.choice([M1, M2, M3, M4, M5, M6, M7]))
        else:
            enemy.attack(igrok)
            print(f"{enemy.name} бьёт в ответ! Ваше HP: {igrok.hp}")
    elif choice == "2":
        print(igrok)
    elif choice == "3":
        print(enemy)
    elif choice == "4":
        I1.healing(igrok)
        print(f"Вы выпили зелье. Ваше HP: {igrok.hp}")    
    elif choice == "0":
        print("Выход из игры.")
        break
    else:
        print("Неверный выбор")

if igrok.hp <= 0:
    print("Вы проиграли!")