# 1

class Athlete:
    def __init__(self,name,age):
        self.name=name
        self.age=age
    def introduce(self):
        print(f"{self.name} is {self.age} years old and is an athlete")
class Swimmer(Athlete):
    pass
tom=Swimmer("Tom",22)
tom.introduce()

# 2 

class Athlete:
    def __init__(self,name,age,sport):
        self.name=name
        self.age=age
        self.sport=sport
    def describe(self):
        print(f"{self.name} competes in {self.sport}")
class Runner(Athlete):
    def __init__(self,name,age):
        super().__init__(name,age,"running")
sara=Runner("Sara",25)
sara.describe()

# 3 

class Athlete:
    def __init__(self,name,age):
        self.name=name
        self.age=age
    def intoduce(self):
        print(f"{self.name} is {self.age} years old and is an athlete. ")
class Cyclist(Athlete):
    def __init__(self,name,age,bike_brand):
        super().__init__(name,age)
        self.bike=bike_brand
    def describe_gear(self):
        print(f"Cyclist: {self.name} rides a {self.bike}")
mike=Cyclist("Mike",30,"Trek")
mike.intoduce()
mike.describe_gear()

# 4 

class Athlete:
    def __init__(self,name,country):
        self.name=name
        self.country=country
    def greet(self):
        print(f"{self.name} repersents {self.country}")
class Swimmer(Athlete):
    def __init__(self,name,country,stroke_style):
        super().__init__(name,country)
        self.stroke_style=stroke_style
class Runner(Athlete):
    def __init__(self,name,country,best_distance):
        super().__init__(name,country)
        self.best_distance=best_distance
class Cyclist(Athlete):
    def __init__(self,name,country,race_type):
        super().__init__(name,country)
        self.race_type=race_type

swimmer=Swimmer("Lior", "Israel", "freestyle")
swimmer.greet()
runner=Runner("Avi", "Kenya", "marathon")
runner.greet()
cyclist= Cyclist("Jan", "France", "road")
cyclist.greet()