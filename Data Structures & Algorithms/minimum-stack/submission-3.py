class MinStack:

    def __init__(self):
        self.stack: list[int] = []
        self.minstack: list[int] = []
        
    def push(self, val: int) -> None:
        self.stack.append(val)
        min_val = min(val, self.minstack[-1] if self.minstack else val)
        self.minstack.append(min_val)

    def pop(self) -> None:
        self.stack.pop()
        self.minstack.pop()

    def top(self) -> int:
        return self.stack[-1]

    def getMin(self) -> int:
        return self.minstack[-1]
        
