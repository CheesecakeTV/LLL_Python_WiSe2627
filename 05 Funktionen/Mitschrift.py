from typing import Any

def fkt() -> Any:
    ...

def fkt2(x: int | str | None):
    assert isinstance(x, (int, str))

fkt2(109.5)

print(isinstance(10.5, object))
print(type(10.5) == object)

print(isinstance(10.5, (str, int, float)))

