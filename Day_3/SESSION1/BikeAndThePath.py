class BikeAndThePath:
    N=4
    def findPath(self,maze,row,col,path):
        if row<0 or col<0 or row>=self.N or col>=self.N:   # row > N --  outofBounds
            return False
        if maze[row][col] == 0: #pothole
            return False
        if row == self.N-1 and col == self.N-1:      # reached grandmas home - last position
            print(path)
            return True                            #i+1 - down  ,  col+1 - right
        maze[row][col]=0
        
        # Down
        if self.findPath(maze,row+1,col,path+"D"):
            return True
        else:
            # Right
            if self.findPath(maze,row,col+1,path+"R"):
                return True
        maze[row][col] = 1
        return False    
    
# Main 
maze = [[1,0,0,0],
        [1,1,0,1],
        [0,1,0,0,],
        [1,1,1,1]]
obj = BikeAndThePath()
obj.findPath(maze,0,0,"")