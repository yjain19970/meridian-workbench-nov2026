from meridian_workbench.decorators import count_calls, retry_transient


@count_calls
@retry_transient(max_attempts=3,base=1,cap=10)
def add(a,b):
    """ Adding two values."""
    return a+b



x= add(1,2)
y= add(2,3)
z= add(3,4)


print("add.callls = ", add.calls)



dict(max_attempts=3, base=0.5, cap=8.0, rng=random.Random(1), sleep=waits.append)





class Multiplier:
    def __init__(self,factor):
        self.factor = factor
    def __call__(self,value):
        return value* self.factor


double = Multiplier(2)
print(double(5))