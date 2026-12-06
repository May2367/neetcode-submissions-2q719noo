class MinStack:

    def __init__(self):
        self.min_val = float("INF")
        self.stack = []
        self.prefix = []

    def push(self, val: int) -> None:
        self.stack.append(val)

        if self.prefix and val < self.prefix[-1]:
            self.prefix.append(val)
            self.min_val = val
        elif not self.prefix:
            self.min_val = val
            self.prefix.append(val)
        else:
            self.prefix.append(self.min_val)


    def pop(self) -> None:
        if not self.stack or not self.prefix:
            return

        val = self.stack.pop(-1)
        curr_min = self.prefix.pop(-1)

        if (curr_min == self.min_val and
            self.prefix and
            curr_min != self.prefix[-1]):

            self.min_val = self.prefix[-1]

    def top(self) -> int:
        return self.stack[-1]

    def getMin(self) -> int:
        return self.prefix[-1]

# O(1) Time for all ops, O(n) Space
