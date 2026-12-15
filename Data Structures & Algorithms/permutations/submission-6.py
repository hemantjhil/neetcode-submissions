class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        output=[]
        def backtrack(perm):
            if len(perm)==len(nums):
                output.append(perm.copy())
                return
            else:
                for num in nums:
                    if num not in perm:
                        perm.append(num)
                        backtrack(perm)
                        perm.pop()
        backtrack([])
        return output
        