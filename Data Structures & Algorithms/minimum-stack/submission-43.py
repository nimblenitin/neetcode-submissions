class MinStack:

    def __init__(self):
        self.mStack = []
        self.stack = []

    def push(self, val: int) -> None:
        mVal = min(val, val if not self.mStack else self.mStack[-1])
        self.stack.append(val)
        self.mStack.append(mVal)

    def pop(self) -> None:
        self.stack.pop()
        self.mStack.pop()

    def top(self) -> int:
        return self.stack[-1]

    def getMin(self) -> int:
        return self.mStack[-1]
