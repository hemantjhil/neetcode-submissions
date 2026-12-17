class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        dep=[[] for i in range(numCourses)]
        indegree=[0]*numCourses
        for crs,pre in prerequisites:
            indegree[crs]+=1
            dep[pre].append(crs)
        q=deque()
        for i in range(numCourses):
            if indegree[i]==0:
                q.append(i)
        res=[]
        while q:
            crs=q.popleft()
            res.append(crs)
            for d in dep[crs]:
                indegree[d]-=1
                if indegree[d]==0:
                    q.append(d)
                    

        return res if len(res)==numCourses else []
