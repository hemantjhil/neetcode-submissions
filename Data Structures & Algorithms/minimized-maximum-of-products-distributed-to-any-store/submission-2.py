class Solution:
    def minimizedMaximum(self, n: int, quantities: List[int]) -> int:

        def canDistribute(x):
            sum=0
            for q in quantities:
                sum+=math.ceil(q/x)
            return sum<=n
        l,r=1,max(quantities)
        res=0
        while l<=r:
            m=(l+r)//2
            if canDistribute(m):
                res=m
                r=m-1
            else:
                l=m+1
        return res        
