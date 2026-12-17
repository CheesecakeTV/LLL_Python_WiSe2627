
# def foo(zahl: int) -> tuple[int, int]:
#     return zahl * 2, zahl * 3
#
# x, y = foo(15)
# print(x, y)

# x, y = (1, 3)
# z = 1, 3
#
# print(x)
# print(y)
# print(z)

def foo(a, b, *x):
    print(a, b, x)

#x, *y, z = (1,2,3,4,5,6)
#print(y)
#foo(1, 7)

x = [
    5,
    7,
    9,
    *[1,2,3,4,5]
]
print(x)

