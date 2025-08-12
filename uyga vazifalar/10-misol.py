import time

def dec(func):
    def wrapper(*args, **kwargs):
        bosh = time.time()
        natija = func(*args, **kwargs)
        tugash = time.time()
        print(f" Vaqt: {tugash - bosh:.6f} sekund")
        return natija
    return wrapper

@dec
def hisob(*args):
    natija = 1
    for son in args:
        natija *= son
    return natija

print( hisob(1,2,3))
