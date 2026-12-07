class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        count=Counter(tasks)
        minheap=[-cnt for cnt in count.values()]
        heapq.heapify(minheap)
        q=deque()
        time=0
        while minheap or q:
            time+=1
            if minheap:
                cnt=1+heapq.heappop(minheap)
                if cnt:
                    q.append([cnt,n+time])
            if q and q[0][1]==time:
                heapq.heappush(minheap,q.popleft()[0])
        return time
