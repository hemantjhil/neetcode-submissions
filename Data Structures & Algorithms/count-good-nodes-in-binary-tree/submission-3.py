# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        q=deque()
        count=0
        q.append([root,-float("inf")])
        while q:
            node,maxSoFar=q.popleft()
            if node.val>=maxSoFar:
                count+=1
            if node.left:
                q.append([node.left,max(maxSoFar,node.val)])
            if node.right:
                q.append([node.right,max(maxSoFar,node.val)])
        return count