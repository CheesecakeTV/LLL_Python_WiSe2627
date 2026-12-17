
x = (1, 2, 3)
x += (5, )
print(x)

x = (1,2,3,5,4,5,6,4,2,3,4,5,1,23)
x = tuple(set(x))
print(x)

def foo(param: list[str | int]) -> tuple[str, str, str | int]: #tuple[str | int, ...]:
    return tuple(param)
