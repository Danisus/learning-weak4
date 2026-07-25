import datetime
import time


def make_multiplier(n):
    def multiplier(x):
        return n * x
    return multiplier

double = make_multiplier(2)
triple = make_multiplier(3)

def log_call(func):
    def wrapper(x):
        print("функция " + func.__name__ + " началась")
        func(x)
        print("функция закончилась")
    return wrapper

def timer(func):
    def wrapper(x):
        print("функция " + func.__name__ + " началась")
        start = time.time()
        func(x)
        end = time.time()
        print("функция закончилась")
        print("функция длилась " + str(end - start) + " ceк")
    return wrapper

@timer
def square(x):
    print(x * x)
    time.sleep(1)

square(2)

def count_up_to(n):
    for i in range(n):
        yield i + 1

for x in count_up_to(3):
    print(x)

print(type(count_up_to(5)))

def count_up_to_true():
    i = 1
    while True:
        yield i
        i += 1


gen = count_up_to_true()
print(gen.__next__())
print(gen.__next__())
print(gen.__next__())
print(gen.__next__())
print(gen.__next__())
