# 🚗✈️🐕 Demonstration of Polymorphism

class Entity:
    def move(self):
        pass

# 🚗 Vehicle Classes
class Car(Entity):
    def move(self):
        return "🚗 Driving on the road"

class Plane(Entity):
    def move(self):
        return "✈️ Flying in the sky"

class Boat(Entity):
    def move(self):
        return "⛵ Sailing on the water"

# 🐾 Animal Classes
class Dog(Entity):
    def move(self):
        return "🐕 Running on all four legs"

class Bird(Entity):
    def move(self):
        return "🐦 Flying in the sky"

class Snake(Entity):
    def move(self):
        return "🐍 Slithering on the ground"


def show_movement(entities):
    for entity in entities:
        print(entity.move())


if __name__ == "__main__":
    # Create a list of different objects
    entities = [Car(), Plane(), Boat(), Dog(), Bird(), Snake()]

    # Show movements
    show_movement(entities)
