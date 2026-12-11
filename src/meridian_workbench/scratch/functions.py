def shout(text):
    return text.upper()


def apply_twice(function, value):
    print("val: ", value)
    return function(value)








# print(apply_twice(shout, "hi"))
# # print(apply_twice(lambda n: n + 3, 10))


# # actions = {"loud": shout, "same": lambda t: t}
# # for name, action in actions.items():
# #     print(name, "->", action("ready"))



def make_multiplier(factor):
    def multiply(number):
        return number*factor

    return multiply

multiply = make_multiplier(2)
print("double:" , multiply)
triple = make_multiplier(3)

print(multiply(10))
print(triple(10))



# Scope and LEGB
# local --> enclosing Function --> global --> buildInt

def make_counter(x):
    count = 0
    def bump():
        nonlocal count
        count += 1
        return count
    return bump

a = make_counter(1)
b = make_counter(2)
print(a(), a(), a(), "|", b())
print("cell contents:", [c.cell_contents for c in a.__closure__])




def add(a,b):
    print("hello")
    return a+b

def sub(a,b):
    print("hello")
    return a-b

def div(a,b):
    print("hello")
    return a/b

