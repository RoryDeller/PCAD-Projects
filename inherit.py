class Dog:
    kennel = 0
    def __init__(self, breed):
        self.breed = breed
        Dog.kennel += 1
    def __str__(self):
        return self.breed + " says: Woof!"
 
 
class SheepDog(Dog):
    def __str__(self):
        return super().__str__() + " Don't run away, Little Lamb!"
 
 
class GuardDog(Dog):
    def __str__(self):
        return super().__str__() + " Stay where you are, Mister Intruder!"

class LowLandDog(SheepDog):
    def __str__(self):
        return Dog.__str__(self) + " I don't like the mountains!"           # super() would only point to Sheepdog
                                                                            # and not the masterclass return string
 
rocky = SheepDog("Collie")
luna = GuardDog("Dobermann") 
sunny = LowLandDog("Azlan")

print(rocky)
print(luna)
print(sunny)

# __str__() are overwritten during inheritence
# __init__() is inherited from master class top of the chain and all of its other properties
# constructors for subclasses are only needed when modifying an object specialised set of attributes when instantiated