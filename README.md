# Object-Oriented Programming Examples in Python

## Overview
This project contains Python examples demonstrating key Object-Oriented Programming (OOP) concepts such as classes, inheritance, encapsulation, and polymorphism.

---

## Dog and Puppy Classes

- **Dog** is the base class with attributes:
  - `name` (string)
  - `age` (int)
  - `__breed` (private string attribute demonstrating encapsulation)

- Methods include:
  - `bark()`: Prints a dog barking message.
  - Getter and setter for the private `__breed` attribute.
  - `describe()`: Prints details about the dog.

- **Puppy** class inherits from `Dog` and adds:
  - `training_level` attribute.
  - Overrides `bark()` method to demonstrate polymorphism.
  - Adds `show_training()` method to display training progress.

---

## Vehicle Classes Demonstrating Polymorphism

- Base class **Vehicle** has a generic `move()` method.
- Derived classes **Car**, **Plane**, and **Boat** each override `move()` to print unique movement messages:
  - `Car.move()` prints "Driving 🚗"
  - `Plane.move()` prints "Flying ✈️"
  - `Boat.move()` prints "Sailing 🚤"

- A list of vehicle instances showcases polymorphic behavior by calling `move()` on each object.

---

## How to Run

- Run the script containing definitions and example usage.
- Observe output demonstrating encapsulation with private attributes and polymorphism through method overriding.

---

## Key Concepts Illustrated

- **Encapsulation:** Private attribute `__breed` hiding internal data inside the Dog class.
- **Inheritance:** Puppy inherits from Dog, sharing and extending functionality.
- **Polymorphism:** Method `bark()` overridden in Puppy; method `move()` overridden in vehicle subclasses.
- **Constructors:** Use of `__init__` to initialize objects with unique attribute values.

---

Feel free to expand these classes or add new examples to deepen your understanding of Python OOP!
