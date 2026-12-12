class Stack:
    """a LIFO stack implemented with a Python list"""
    def __init__(self):
        self.items = []

    def push(self, x):
        """add x to the top of the stack"""
        self.items.append(x)

    def pop(self):
        """remove and return the top item, or None if empty"""
        if self.is_empty():
            return None
        return self.items.pop()

    def peek(self):
        """return the top item without removing it, or None if empty"""
        if self.is_empty():
            return None
        return self.items[-1]

    def is_empty(self):
        """return True if the stack has no items"""
        return len(self.items) == 0

    def size(self):
        """return the number of items in the stack"""
        return len(self.items)


s = Stack()
assert s.is_empty() is True
s.push(1); s.push(2); s.push(3)
assert s.peek() == 3
assert s.pop() == 3
assert s.size() == 2
assert s.is_empty() is False
print("ok")