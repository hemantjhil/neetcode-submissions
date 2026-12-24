class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        
        def binary(l,r):
            if l==r:
                return l
            m=(l+r)//2
            sum=0
            for p in piles:
                sum+=math.ceil(p/m)
            
            if sum<=h:
                return binary(l,m)
            else:
                return binary(m+1,r)
        return binary(1,max(piles))



        