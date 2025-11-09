from typing import Iterator

def float_range(start: float, stop: float, step: float) -> Iterator[float]:
    if step == 0:
        raise ValueError("step cannot be zero")
    current = start
    if step > 0:
        while current < stop:
            yield current
            current += step
    else:
        while current > stop:
            yield current
            current += step

print(f"Ex1 {list(float_range(1.0, 2.0, 0.3))}")
print(f"Ex2 {list(float_range(5.0, 3.0, -0.5))}")
def walk_tree(data: dict) -> Iterator[str]:
    for key, value in data.items():
        yield key
        if isinstance(value, dict):
            yield from walk_tree(value)

tree = {"a": {"b": {"c": 1}}, "d": 2}
print(f"walk tree:{list(walk_tree(tree))}")