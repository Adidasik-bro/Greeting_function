name = input()

def greet(name):
    if name == "":
        return "Привет, гость!"
    return "Привет, " + name + "!"

print(greet(name))