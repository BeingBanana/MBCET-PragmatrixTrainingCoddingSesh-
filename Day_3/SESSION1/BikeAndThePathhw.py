class BikeAndThePathhw:
    N=4
    def FindPath(self,maze,row,col,path):
        if row<0 or col<0 or row>=self.N or col>=self.N:
            return False
        if maze[row][col] == 0:
            return False
        if row == self.N-1 and col == self.N-1:
            print(path)
            return True
        maze[row][col]=0
        
        # Down
        if self.FindPath(maze,row+1,col,path+"D"):
            return True
        #Right
        if self.FindPath(maze,row,col+1,path+"R"):
            return True
        #Top
        if self.FindPath(maze,row-1,col,path+"T"):
            return True
        #Left
        if self.FindPath(maze,row,col-1,path+"L"):
            return True
        maze[row][col]=1
        return False
    
# Main
maze = [[1,1,1,1],
        [1,1,0,1],
        [0,0,1,1],
        [1,1,1,1]]
obj = BikeAndThePathhw()
obj.FindPath(maze,0,0,"")
            