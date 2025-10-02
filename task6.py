class Animal:
    def __init__(self, name, age, place):
        self.name = name
        self.age = age
        self.place = place

    def info(self):
        return f"{self.name}, {self.age} years, lives in {self.place}"


class Mammal(Animal):
    def __init__(self, name, age, place, fur):
        super().__init__(name, age, place)
        self.fur = fur

    def sound(self):
        return f"{self.name} makes mammal sounds."


class Reptile(Animal):
    def __init__(self, name, age, place, venom):
        super().__init__(name, age, place)
        self.venom = venom

    def move(self):
        return f"{self.name} crawls."


class ZooShow:
    def __init__(self):
        self.shows = {
            "Mammals": {
                "desc": "Lions, tigers and monkeys.",
                "price": 10,
                "how": "Funny tricks with trainers."
            },
            "Reptiles": {
                "desc": "Snakes and crocodiles.",
                "price": 8,
                "how": "Show and tell about reptiles."
            }
        }

    def show_info(self):
        print("Zoo shows today:")
        for s, d in self.shows.items():
            print(f"{s}: {d['desc']}")

    def ticket(self, name):
        if name in self.shows:
            d = self.shows[name]
            print(f"\nYou chose: {name}")
            print(f"Price: {d['price']}$")
            print(f"Show: {d['how']}")
        else:
            print("No such show.")


lion = Mammal("Lion", 5, "Savanna", "golden")
snake = Reptile("Cobra", 2, "Jungle", True)

print(lion.info())
print(lion.sound())
print(snake.info())
print(snake.move())

zoo = ZooShow()
zoo.show_info()
zoo.ticket("Mammals")
zoo.ticket("Reptiles")
