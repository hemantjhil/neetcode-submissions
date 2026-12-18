class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        r,c=len(grid),len(grid[0])
        q=deque()
        freshOrange=0
        
        for i in range(r):
            for j in range(c):
                if grid[i][j]==2:
                    q.append((i,j))
                elif grid[i][j]==1:
                    freshOrange+=1
        if freshOrange==0:
            return 0
        direction=[[1,0],[-1,0],[0,1],[0,-1]]
        count=0
        while q and freshOrange>0:
            count+=1
            for _ in range(len(q)):
                i,j =q.popleft()
                
                for d in direction:
                    i1,j1=i+d[0],j+d[1]
                    if 0<=i1<r and 0<=j1<c and grid[i1][j1]==1:
                    #if :
                        grid[i1][j1]=2
                        freshOrange-=1
                        q.append((i1,j1))
        return count if freshOrange==0 else -1



        
        