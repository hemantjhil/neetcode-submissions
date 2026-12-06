class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        # hashmap of tasks counts A:3,B:2
        count=Counter(tasks)
        time=0
        maxHeap=[-cnt for cnt in count.values()]
        heapq.heapify(maxHeap)
        q=deque() # [-cnt,idleTime]
        while maxHeap or q:
            time+=1
            if maxHeap:
                cnt=1+heapq.heappop(maxHeap)
                if cnt:
                    q.append([cnt,time+n])
            if q and q[0][1]==time:
                heapq.heappush(maxHeap,q.popleft()[0])
        return time
                
        