class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        output=[]
        def backtrack(perm,pick):
            if len(perm)==len(nums):
                output.append(perm[:])
            else:
                for i in range(len(nums)):
                    if not pick[i]:
                        perm.append(nums[i])
                        pick[i]=True
                        backtrack(perm,pick)
                        perm.pop()
                        pick[i]=False
        backtrack([],[False]*len(nums))
        return output
        