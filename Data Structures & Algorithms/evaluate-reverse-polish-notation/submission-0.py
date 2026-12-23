class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        operator=["+","-","*","/"]
        stack=[]
        for t in tokens:
            res=0
            if t in operator:
                op1,op2=stack.pop(),stack.pop()
                if t=="+":
                    res=(op1)+(op2)
                elif t=="-":
                    res=op2-op1
                elif t=="*":
                    res=op1*op2
                elif t=="/":
                    res=int(float(op2/op1))
                stack.append(int(res))
            else:
                stack.append(int(t))
        return stack.pop() if stack else -1