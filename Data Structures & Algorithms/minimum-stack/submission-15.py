class MinStack:

    def __init__(self):
        self.arr = []
        self.curmin = float('inf')

    def push(self, val: int) -> None:
        self.curmin = min(self.curmin, val)
        self.arr.append([val, self.curmin])
        

    def pop(self) -> None:
        self.arr.pop()
        if (self.arr):
            self.curmin = self.arr[-1][1]
        else:
            self.curmin = float('inf')

    def top(self) -> int:
        return self.arr[-1][0]

    def getMin(self) -> int:
        return self.arr[-1][1]
