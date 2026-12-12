class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:

        indegree=[0]*numCourses
        adj=[[] for i in range(numCourses)]
        for dst,src in prerequisites:
            indegree[dst]+=1
            adj[src].append(dst)
        q=deque()
        for i in range(numCourses):
            if indegree[i]==0:
                q.append(i)
        res=[]
        while q:
            v=q.popleft()
            res.append(v)
            for u in adj[v]:
                indegree[u]-=1
                if indegree[u]==0:
                    q.append(u)
        return res if len(res)==numCourses else []

        