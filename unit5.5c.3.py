# mypackage/__init__.py
# (can be left empty)

# mypackage/greetings.py
def hello(name):
    return f"Hello, {name}!"

# mypackage/calc.py
def add(a, b):
    return a + b
from mypackage.greetings import hello
from mypackage.calc import add

print(hello("Anu"))
print("Sum:", add(10, 5))