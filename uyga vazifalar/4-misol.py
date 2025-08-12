def dec(func):
    def wrapper(*args):
        natija = func(*args)
        return natija
    return wrapper

@dec
def kopaytma(*args):
    natija = 1
    for son in args:
        natija *= son
    return natija

print(kopaytma(2, 3, 10))
