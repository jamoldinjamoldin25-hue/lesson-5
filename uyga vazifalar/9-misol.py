def dec(func):
    def wrapper():
        filtr = [s for s in func if s > 0 and s % 2 == 0]
        return filtr
    return wrapper

@dec
def musbat_juft(sonlar):
    return sonlar

print(musbat_juft([-2, -1, 0, 2, 4, 5]))
