import time


class Stopwatch:
    def __enter__(self):
        self.start = time.perf_counter()
        print("enter")
        return self
    def __exit__(self, exc_type, exc, tb):
        self.ms = round((time.perf_counter() - self.start) * 1000)
        print("exit, error was:", exc_type.__name__ if exc_type else None)
        return False   # False = do not hide the error


with Stopwatch() as sw:
    time.sleep(0.05)
print("ms >= 50:", sw.ms >=50)


print("Now moving belowwww=========")

try:
    with Stopwatch():
        raise ValueError("boom!!!")
except ValueError as e:
    print("caught outside! ",e)



## @contextmanager --- This as a HW to everyone so that you understa