"""
Lesson 2: Classes & Object-Oriented Programming (OOP)
-----------------------------------------------------
Why this matters for AI/ML:
In PyTorch and scikit-learn, every model is a Class:
  model = LinearRegression()
  model.fit(X, y)
  model.predict(X_new)

A Class is a blueprint that bundles DATA (attributes) + ACTIONS (methods).
"""


class Hero:
    def __init__(self, name, hp):
        # __init__ runs automatically when you create a new Hero
        self.name = name
        self.hp = hp

    def take_damage(self, amount):
        self.hp -= amount
        print(f"{self.name} took {amount} damage! HP left: {self.hp}")

    def heal(self, amount):
        self.hp += amount
        print(f"{self.name} healed {amount}! HP now: {self.hp}")


# Create an object (instance) from the Hero blueprint
hero1 = Hero("Dark Shadow", 100)
hero1.take_damage(25)
hero1.heal(15)


# --- AI/ML Preview: A tiny Neuron class! ---
class SimpleNeuron:
    def __init__(self, weight, bias):
        self.weight = weight
        self.bias = bias

    def predict(self, x):
        return (self.weight * x) + self.bias


neuron = SimpleNeuron(weight=2.0, bias=5.0)
print("Neuron prediction for x=10:", neuron.predict(10))


# --- Amrish's exercise ---
class Simpledneutorn:
    def __init__(self, bias, weight):
        self.bias = bias
        self.weight = weight

    def amt(self, x):
        return (self.weight * x) + self.bias


neutorn = Simpledneutorn(weight=6.0, bias=5.1)
print("Amrish's neuron output:", neutorn.amt(10))
