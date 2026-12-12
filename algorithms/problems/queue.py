from collections import deque
class Queue:
    """a FIFO queue implemented with collections.deque"""

    def __init__(self):
        self.items = deque()

    def enqueue(self, x):
        """add x to the back of the queue"""
        self.items.append(x)

    def dequeue(self):
        """remove and return the front item, or None if empty"""
        if self.is_empty():
            return None
        return self.items.popleft()

    def front(self):
        """return the front item without removing it, or None if empty"""
        if self.is_empty():
            return None
        return self.items[0]

    def is_empty(self):
        """return True if the queue has no items"""
        return len(self.items) == 0

    def size(self):
        """return the number of items in the queue"""
        return len(self.items)


q = Queue()
assert q.is_empty() is True
q.enqueue(1); q.enqueue(2); q.enqueue(3)
assert q.front() == 1
assert q.dequeue() == 1
assert q.size() == 2
assert q.is_empty() is False
print("ok")