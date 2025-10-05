class Cat:
    def __init__(self, name, age):
        self.name = name
        self.age = age
        self.hunger = 50
        self.energy = 50
        self.mood = 50

    def feed(self):
        print(f"{self.name} поїв(ла) ")
        self.hunger = max(0, self.hunger - 30)
        self.mood = min(100, self.mood + 10)
        self.energy = min(100, self.energy + 5)

    def play(self):
        if self.energy < 20:
            print(f"{self.name} занадто втомлений(а), щоб грати ")
        else:
            print(f"{self.name} грається з клубком ниток ")
            self.energy = max(0, self.energy - 20)
            self.hunger = min(100, self.hunger + 10)
            self.mood = min(100, self.mood + 20)

    def sleep(self):
        print(f"{self.name} спить... ")
        self.energy = min(100, self.energy + 40)
        self.hunger = min(100, self.hunger + 10)
        self.mood = min(100, self.mood + 5)

    def status(self):
        print(f"\nСтатус {self.name}:")
        print(f"Вік: {self.age} років")
        print(f"Голод: {self.hunger}/100")
        print(f"Енергія: {self.energy}/100")
        print(f"Настрій: {self.mood}/100\n")


my_cat = Cat("Мурчик", 2)

my_cat.status()
my_cat.play()
my_cat.feed()
my_cat.sleep()
my_cat.status()
