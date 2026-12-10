from typing import List
class Solution:
    def calPoints(self, operations: List[str]) -> int:
        stk = []
        curr_sum = 0
        for i in operations:
            if i == '+':
                stk.append(stk[-1] + stk[-2])
            elif i == "D":
                stk.append(2*stk[-1])
            elif i == "C":
                stk.pop()
            else:
                stk.append(int(i))

        print(stk)
        
        return sum(stk)
        
    



        