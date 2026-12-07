"""Examples of Python built-in functions."""

import io
import sys
import tempfile
from pathlib import Path


print("abs():", abs(-12))
print("all():", all([True, 1, "yes"]))
print("any():", any([False, 0, "Python"]))
print("ascii():", ascii("Caf\u00e9"))
print("bin():", bin(10))
print("bool():", bool(""), bool("Python"))

print("bytearray():", bytearray(b"Py"))
print("bytes():", bytes([80, 121]))
print("callable():", callable(print), callable(123))
print("chr():", chr(65))


class Example:
    label = "class value"

    @classmethod
    def class_demo(cls):
        return cls.label

    @staticmethod
    def static_demo(value):
        return value * 2

    def __init__(self, value):
        self.value = value

    @property
    def doubled(self):
        return self.value * 2

    @doubled.setter
    def doubled(self, value):
        self.value = value // 2


example = Example(5)
print("classmethod():", Example.class_demo())
print("compile():", eval(compile("2 + 3", "<example>", "eval")))
print("complex():", complex(2, 3))

example.extra = "temporary"
print("dir() before delattr():", "extra" in dir(example))
delattr(example, "extra")
print("delattr():", "extra" in dir(example))

print("dict():", dict(name="Python", year=1991))
print("divmod():", divmod(17, 5))
print("enumerate():", list(enumerate(["red", "green"], start=1)))
print("dir():", "value" in dir(example))

print("eval():", eval("10 + 5"))
namespace = {}
exec("answer = 6 * 7", namespace)
print("exec():", namespace["answer"])

print("filter():", list(filter(lambda number: number % 2 == 0, range(7))))
print("float():", float("3.14"))
print("format():", format(1234, ","))
print("frozenset():", frozenset([1, 2, 2, 3]))

print("getattr():", getattr(example, "value"))
print("globals():", "Example" in globals())
print("hasattr():", hasattr(example, "value"))
print("hash():", hash("Python"))
print("help():", callable(help))
print("hex():", hex(255))
print("id():", id(example))

original_stdin = sys.stdin
try:
    sys.stdin = io.StringIO("Ada\n")
    print("input():", input("Name: "))
finally:
    sys.stdin = original_stdin

print("int():", int("42"))
print("isinstance():", isinstance(example, Example))
print("issubclass():", issubclass(Example, object))
print("iter()/next():", end=" ")
iterator = iter(["A", "B"])
print(next(iterator), next(iterator))

values = [10, 20, 30]
print("len():", len(values))
print("list():", list("Python"))


def show_locals():
    local_value = 42
    print("locals():", "local_value" in locals())


show_locals()
print("map():", list(map(lambda number: number * number, [1, 2, 3])))
print("max():", max(values))

memory = memoryview(b"Python")
print("memoryview():", memory.tobytes())
print("min():", min(values))

print("next():", next(iter(["only item"])))
print("object():", object().__class__.__name__)
print("oct():", oct(10))

with tempfile.TemporaryDirectory() as directory:
    file_path = Path(directory) / "sample.txt"
    with open(file_path, "w", encoding="utf-8") as file:
        file.write("Hello")
    with open(file_path, "r", encoding="utf-8") as file:
        print("open():", file.read())

print("ord():", ord("A"))
print("pow():", pow(2, 8))
print("print():", "Hello, Python!")

print("property():", example.doubled)
example.doubled = 12
print("property setter:", example.value)
print("range():", list(range(1, 6)))
print("repr():", repr("Python"))
print("reversed():", list(reversed([1, 2, 3])))
print("round():", round(4.567, 2))

print("set():", set([1, 2, 2, 3]))
setattr(example, "status", "ready")
print("setattr():", example.status)
print("slice():", "Python"[slice(0, 3)])
print("sorted():", sorted([3, 1, 2]))
print("staticmethod():", Example.static_demo(4))

print("str():", str(123))
print("sum():", sum([1, 2, 3, 4]))


class ParentExample:
    def greeting(self):
        return "Hello"


class ChildExample(ParentExample):
    def greeting(self):
        return super().greeting() + ", Python"


print("super():", ChildExample().greeting())
print("tuple():", tuple([1, 2, 3]))
print("type():", type(example).__name__)
print("vars():", "value" in vars(example))
print("zip():", list(zip(["A", "B"], [1, 2])))