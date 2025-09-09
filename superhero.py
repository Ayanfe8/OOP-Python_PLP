class Superhero:
    def __init__(self, name, power, catchphrase, power_level):
        self.name = name
        self.power = power
        self.catchphrase = catchphrase
        self._power_level = power_level  # Encapsulated attribute

    def introduce(self):
        return f"I am {self.name}, my power is {self.power}!"
    
    def get_power_level(self):
        return self._power_level
    
    def speak(self):
        return f"{self.name} says: {self.catchphrase}"

    def use_power(self):
        return f"{self.name} uses {self.power}!"
    
    def boost_power(self, amount):
        self._power_level += amount
        return f"{self.name}'s power level increased to {self._power_level}."


class FlyingHero(Superhero):
    def __init__(self, name, power, catchphrase, power_level, flight_speed):
        super().__init__(name, power, catchphrase, power_level)
        self.flight_speed = flight_speed

    def use_power(self):
        return f"{self.name} soars through the sky at {self.flight_speed} km/h!"


class Speedster(Superhero):
    def __init__(self, name, power, catchphrase, power_level, top_speed):
        super().__init__(name, power, catchphrase, power_level)
        self.top_speed = top_speed

    def use_power(self):
        return f"{self.name} runs faster than {self.top_speed} km/h!"
    
class Telepath(Superhero):
    def __init__(self, name, power, catchphrase, power_level, mind_range):
        super().__init__(name, power, catchphrase, power_level)
        self.mind_range = mind_range

    def use_power(self):
        return f"{self.name} reads minds within a {self.mind_range} km radius!"
    
class Elementalist(Superhero):
    def __init__(self, name, power, catchphrase, power_level, element):
        super().__init__(name, power, catchphrase, power_level)
        self.element = element

    def use_power(self):
        return f"{self.name} controls the element of {self.element}!"   
    
class ShapeShifter(Superhero):
    def __init__(self, name, power, catchphrase, power_level, forms):
        super().__init__(name, power, catchphrase, power_level)
        self.forms = forms  # List of forms the shape-shifter can take

    def use_power(self):
        return f"{self.name} transforms into: {', '.join(self.forms)}!"

class TechGenius(Superhero):
    def __init__(self, name, power, catchphrase, power_level, gadgets):
        super().__init__(name, power, catchphrase, power_level)
        self.gadgets = gadgets  # List of gadgets

    def use_power(self):
        return f"{self.name} uses high-tech gadgets: {', '.join(self.gadgets)}!"


if __name__ == "__main__":
    heroes = [
        FlyingHero("Aero", "Flight", "To the skies!", 85, 300),
        Speedster("Flash", "Super Speed", "Catch me if you can!", 90, 400),
        Telepath("Mindwave", "Telepathy", "I know your thoughts.", 80, 50),
        Elementalist("Terra", "Earth Control", "Feel the power of the earth!", 75, "Earth"),
        ShapeShifter("Morph", "Shape Shifting", "I can be anyone!", 70, ["Lion", "Eagle", "Shark"]),
        TechGenius("Gizmo", "Tech Mastery", "Technology is my weapon.", 95, ["Grapple Gun", "Hologram Projector"])
    ]

    for hero in heroes:
        print(hero.introduce())
        print(hero.speak())
        print(hero.get_power_level())
        print(hero.use_power())
        print(hero.boost_power(10))
