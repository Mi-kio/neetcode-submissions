class MinStack:

    def __init__(self):
        self.stk = []
        self.min_stk = []


    def push(self, val: int) -> None:
        self.stk.append(val)

        if self.min_stk:
            current_min = min(val, self.min_stk[-1])
        else:
            current_min = val

        self.min_stk.append(current_min)

        
    def pop(self) -> None:
        self.stk.pop()
        self.min_stk.pop()


    def top(self) -> int:
        if self.stk:
            return self.stk[-1]
        
        

    def getMin(self) -> int:
        return self.min_stk[-1]

        
