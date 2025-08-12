def toq(func):
    def wrapper(*args):
        for i in args:
            if i % 2 == 0:
                return " toq son kiriting!"
        return func(*args)
    return wrapper

@toq
def yigindi(*args):
    return sum(args)

print(yigindi(1, 3, 5))
print( yigindi(1, 4, 5))  
