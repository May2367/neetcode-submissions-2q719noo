class MinStack:

    def __init__(self):
        self.stack = []
        self.prefix = []

    def push(self, val: int) -> None:
        self.stack.append(val)
        
        if self.prefix:
            self.prefix.append(min(self.prefix[-1], val))
        else:
            self.prefix.append(val)

    def pop(self) -> None:
        if self.stack and self.prefix:
            self.stack.pop(-1)
            self.prefix.pop(-1)

    def top(self) -> int:
        return self.stack[-1]

    def getMin(self) -> int:
        return self.prefix[-1]

# O(1) Time for all ops, O(n) Space
