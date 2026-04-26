class Dog:

    def __init__(self, name, age, breed="Mutt"):
        self.name = name
        self.age = age
        self.breed = breed
        print(f"A new dog, {self.name}, has been created.")

    def bark(self):
        print(f"{self.name} says WOOF!")

    def get_age_in_dog_years(self, factor=7):
        return self.age * factor


dog1 = Dog("Fido", 5, "Golden Retriever")
dog2 = Dog("Spot", 2, "Dalmatian")

print(f"\n{dog1.name} is a {dog1.breed} and is {dog1.age} years old.")
print(f"{dog2.name} is a {dog2.breed} and is {dog2.age} years old.")

dog1.bark()
dog2.bark()

dog_years = dog1.get_age_in_dog_years()
print(f"{dog1.name} is about {dog_years} dog years old.")