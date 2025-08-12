def dec(func):
    def wrapper(*args):
        natija = func(*args).split()
        return ' '.join(natija[::-1])
    return wrapper

@dec
def test():
    return 'Hello world'
print(test())
