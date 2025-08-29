# Base class Dog
class Dog:
    def __init__(self, name, age, breed):
        self.name = name
        self.age = age
        self.__breed = breed

    def bark(self):
        print(f"{self.name} says: Woof!")

    def get_breed(self):
        return self.__breed

    def set_breed(self, breed):
        self.__breed = breed

    def describe(self):
        print(f"{self.name} is a {self.age} year old {self.__breed}.")

# Derived class Puppy (inherits Dog)
class Puppy(Dog):
    def __init__(self, name, age, breed, training_level):
        super().__init__(name, age, breed)
        self.training_level = training_level

    def bark(self):
        print(f"{self.name} says: Yip! (I am a puppy)")

    def show_training(self):
        print(f"{self.name}'s training level is {self.training_level}.")

# Usage example
if __name__ == "__main__":
    mufasa = Dog("Mufasa", 5, "German Shepherd")
    mufasa.describe()
    mufasa.bark()
    print(f"Breed accessed via getter: {mufasa.get_breed()}")

    simba = Puppy("Simba", 1, "German Shepherd", "Basic")
    simba.describe()
    simba.bark() 
    simba.show_training()
