class QueueWithTwoStacks:
    """a FIFO queue built from two stacks (lists with append/pop only)"""

    def __init__(self):
        self.in_stack = []
        self.out_stack = []

    def push(self, x):
        """add x to the back of the queue"""
        self.in_stack.append(x)

    def _transfer(self):
        """move all elements from in_stack to out_stack (reverses order)"""
        while self.in_stack:
            self.out_stack.append(self.in_stack.pop())

    def pop(self):
        """remove and return the front item, or None if empty."""
        if self.is_empty():
            return None
        if not self.out_stack:
            self._transfer()
        return self.out_stack.pop()

    def peek(self):
        """return the front item without removing it, or None if empty."""
        if self.is_empty():
            return None
        if not self.out_stack:
            self._transfer()
        return self.out_stack[-1]

    def is_empty(self):
        """return True if the queue has no elements."""
        return not self.in_stack and not self.out_stack


q = QueueWithTwoStacks()
assert q.is_empty()
q.push(1)
q.push(2)
assert q.peek() == 1
assert q.pop() == 1
q.push(3)
assert q.pop() == 2
assert q.pop() == 3
assert q.is_empty()
assert q.pop() is None
print("ok")