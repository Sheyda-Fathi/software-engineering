def hanoi(n, source, target, spare):
    """return the list of moves that solves the Tower of Hanoi for n disks"""
    if n == 0:
        return []
    moves = hanoi(n - 1, source, spare, target)
    moves.append((source, target))
    moves.extend(hanoi(n - 1, spare, target, source))
    return moves


assert hanoi(0, 'A', 'C', 'B') == []
assert hanoi(1, 'A', 'C', 'B') == [('A', 'C')]
assert hanoi(2, 'A', 'C', 'B') == [('A', 'B'), ('A', 'C'), ('B', 'C')]
assert hanoi(3, 'A', 'C', 'B') == [
    ('A', 'C'), ('A', 'B'), ('C', 'B'),
    ('A', 'C'), ('B', 'A'), ('B', 'C'), ('A', 'C'),
]
assert len(hanoi(5, 'A', 'C', 'B')) == 31
print("ok")