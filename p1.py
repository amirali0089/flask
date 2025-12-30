import threading


def func(x):
    print(10*x)


t1 = threading.Thread(target=func, args=(10,))
t2 = threading.Thread(target=func, args=(20,))

t1.start()
t2.start()

t1.join()
t2.join()
