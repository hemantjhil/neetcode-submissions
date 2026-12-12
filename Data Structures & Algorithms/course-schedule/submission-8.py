class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        indegree=[0]*numCourses
        adj=[[] for i in range(numCourses)]
        for src,dst in prerequisites:
            indegree[dst]+=1
            adj[src].append(dst)
        q=deque()
        for num in range(numCourses):
            if indegree[num]==0:
                q.append(num)
        counter=0
        while q:
            counter+=1
            crs=q.popleft()
            for nei in adj[crs]:
                indegree[nei]-=1
                if indegree[nei]==0:
                    q.append(nei)
        return counter==numCourses