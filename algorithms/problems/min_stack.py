class MinStack:
    """a LIFO stack that also supports o(1) get_min()"""
    def __init__(self):
        self.items = []
        self.min_stack = []

    def push(self, x):
        """add x to the top of the stack"""
        self.items.append(x)
        if not self.min_stack or x <=self.min_stack[-1]:
            self.min_stack.append(x)

    def pop(self):
        """remove and return the top item, or None if empty"""
        if self.is_empty():
            return None
        x = self.items.pop()
        if x == self.min_stack[-1]:
            self.min_stack.pop()
        return x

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
    def get_min(self):
        """return the current minimum  or None is empty"""
        if self.is_empty():
            return None
        return self.min_stack[-1]


ms = MinStack()
ms.push(5); ms.push(3); ms.push(7)
assert ms.get_min() == 3
ms.pop()
assert ms.get_min() == 3
ms.pop()
assert ms.get_min() == 5
ms.push(1)
assert ms.get_min() == 1
print("ok")