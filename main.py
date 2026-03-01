import colorama

cr = colorama

def First_Function():
    pass

class User:
    pass

print(colorama.__name__)
print(cr.__name__)
print(First_Function.__name__)
print(User.__name__)

class FirstClass:
    pass

class SecondClass(FirstClass):
    pass

print(issubclass(FirstClass, SecondClass))
print(issubclass(SecondClass, FirstClass))