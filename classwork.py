class Pet:
    def __init__(self, name, species, age):
        self.name = name
        self.species = species
        self.age = age

    def display(self):
        print(f"The name of my Pet is {self.name}, It is a {self.species} and it is {self.age} years old")

    def celebrate(self):
        print(f"Happy Birthday to my beautiful {self.name}")

cat = Pet("cole", "Maine Coon", 2)
cat.display()
cat.celebrate()
