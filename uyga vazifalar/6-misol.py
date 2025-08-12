def dec(func):
    def wrapper(*args):
        natija = func(*args)
        return natija
    return wrapper

@dec
def test(sonlar):
    return max(sonlar), min(sonlar)

print(test([2, 3, 10,221,32,6,0,1]))