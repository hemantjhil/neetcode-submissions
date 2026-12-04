class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        i,j=0,0
        res,curr=nums[0],0
        while j<len(nums):
            curr+=nums[j]
            res=max(res,curr)
            if curr<0:
                curr=0
            #res=max(res,curr)
            j+=1
        return res