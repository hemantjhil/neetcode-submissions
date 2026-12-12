class Solution:
    def minimumTime(self, n: int, relations: List[List[int]], time: List[int]) -> int:
        indegree=[0]*n
        adj=[[] for i in range(n)]
        for src,dst in relations:
            adj[src-1].append(dst-1)
            indegree[dst-1]+=1
        q=deque()
        finishTime=[0]*n
        for i in range(n):
            if indegree[i]==0:
                q.append(i)
                finishTime[i]=time[i]
        counter=0
        while q:
            v=q.popleft()
            counter+=1
            for u in adj[v]:
                finishTime[u]=max(finishTime[u],finishTime[v]+time[u])
                indegree[u]-=1
                if indegree[u]==0:
                    q.append(u)
        return max(finishTime) if counter==n else -1

        