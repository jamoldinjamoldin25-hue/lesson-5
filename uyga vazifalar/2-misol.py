def dec(func):
    def wrapper(*args):
        natija = func(*args).replace(" ", "")
        return natija
    return wrapper

@dec
def test():
    return '  Hello       wo   rld'
print(test())