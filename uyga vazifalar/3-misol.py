def dec(func):
    def wrapper(*args):
        natija = func(*args).lower()
        return natija
    return wrapper

def deco(func):
    def wrapper(*args):
        summ = func(*args) + '***'
        return summ
    return wrapper

@deco
@dec
def test():
    return 'HelLo WorlD'
print(test())
