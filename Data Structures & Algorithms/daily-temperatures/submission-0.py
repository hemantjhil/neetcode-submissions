class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        # here we create a stack and we will push if the value is less or equal otherwise if greater will pop it
        res=[0]*len(temperatures)
        stack=[]
        for i,t in enumerate(temperatures):
            while stack and t>stack[-1][0]:
                stackT,stackInd=stack.pop()
                res[stackInd]=i-stackInd
            stack.append((t,i))
        return res
        