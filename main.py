class Edge:
    def __init__(self, src, dest, cost):
        self.src = src
        self.dest = dest
        self.cost = cost            
            
class FloydWarshall:
  def __init__(self, V) -> None:
    self.V = V
    self.dist = [ [float('inf') for i in range(self.V)] for j in range(self.V)]
    self.pred = [ [None for i in range(self.V)] for j in range(self.V)]

  def add_undirected_edge(self, src, dest, cost):
    self.add_directed_edge(src, dest, cost)
    self.add_directed_edge(dest, src, cost)
  
  def add_directed_edge(self, src, dest, cost):
    self.dist[edge.src][edge.dest] = edge.cost
    self.pred[edge.src][edge.dest] = edge.src

  def compute_shortest_path(self):
    for k in range(0, self.V):
      for i in range(0, self.V):
        for j in range(0, self.V):
          if (self.dist[i][k]+self.dist[k][j] < self.dist[i][j]):
            self.dist[i][j] = self.dist[i][k]+self.dist[k][j]
            self.pred[i][j] = self.pred[k][j]
  
  def get_shortest_path(self, src, dest):
    start = src
    end = dest
    path = []
    
    while end != start:
      path.append(end)
      end = self.pred[start][end]

    path.append(start)
    path.reverse()
    return self.dist[src][dest], path

#Helper Functions

def create_board(s1,s2):
    return FloydWarshall(s1*s2)

def print_board(floyd,source):
    for i in floyd.dist[source]:
        if i == float('inf'):
            print(-1)
        else:
            print(i)

def pawn(s1,s2,x1,y1,cl, occupied):
    temp = []
    for i in range(s2-y1-1):
        v1, v2 = cl+s1*i, cl+s1*(i+1)
        if v2 in occupied:
            break
        temp.append(Edge(v1,v2,1))
        #print((v1,v2,cost))
    return temp

def rook(s1,s2,x1,y1, occupied):
    cl = (y1)*s1 + x1
    temp = []
    for i in range(s2-y1-1): #Vertices above
        v2 = cl + s1*(i+1)
        if v2 in occupied:
            break
        temp.append(Edge(cl,v2,1))

    for i in range(y1): #Vertices below
        v2 = cl -s1*(i+1)
        if v2 in occupied: 
            break
        temp.append(Edge(cl,v2,1))

    for i in range(x1): #Vertices left
        v2 = cl -(i+1)
        if v2 in occupied:
            break
        temp.append(Edge(cl,v2,1))

    for i in range(s1-x1-1): #Vertices right
        v2 = cl +(i+1)
        if v2 in occupied:
            break
        temp.append(Edge(cl,v2,1))    
    return temp


def bishop(s1,s2,x1,y1, occupied):
    temp = []
    cl = (y1)*s1 + x1
    for i in range(min(y1,s1-x1-1)): #shift bot-right
        v2 = cl-s1*(i+1)+(i+1)
        if v2 in occupied:
            break
        temp.append(Edge(cl,v2,1))
    # print('br')
    for i in range(min(x1,s2-y1-1)): #shift top-left
        v2 = cl+s1*(i+1)-(i+1) 
        if v2 in occupied:
            break
        temp.append(Edge(cl,v2,1))
    # print('tl')
    for i in range(min(x1,y1)): #shift bot-left
        v2 = cl-s1*(i+1)-(i+1)
        if v2 in occupied:
            break
        temp.append(Edge(cl,v2,1))
        # print((v1,v2,cost))
    # print('bl')
    for i in range(min(s1-x1-1,s2-y1-1)): #shift top-right
        v2 = cl+s1*(i+1)+(i+1)
        if v2 in occupied:
            break
        temp.append(Edge(cl,v2,1))
        # print((v1,v2,cost))
    # print('tr')
    return temp

def king(s1,s2,x1,y1,occupied):
    temp = []
    i = (y1)*s1 + x1
    if i%s1: #If not in the first column
        if i-1 not in occupied:
            temp.append(Edge(i,i-1,1)) #left
    if (i+1)%s1: #If not in the last column
        if i+1 not in occupied:
            temp.append(Edge(i,i+1,1)) #right
    if i+s1 < s1*s2: #if not in the top row
        if i+s1 not in occupied: 
            temp.append(Edge(i,i+s1,1)) #up

        if i%s1: 
            if i+s1-1 not in occupied:
                temp.append(Edge(i,i+s1-1,1)) #tl
        if (i+1)%s1:
            if i+s1+1 not in occupied:
                temp.append(Edge(i,i+s1+1,1)) #tr

    if i-s1 >= 0: #If not in bottom row
        if i-s1 not in occupied:
            temp.append(Edge(i,i-s1,1)) #down

        if i%s1:
            if i-s1-1 not in occupied:
                temp.append(Edge(i,i-s1-1,1)) #bl
        if (i+1)%s1: #br
            if i-s1+1 not in occupied:
                temp.append(Edge(i,i-s1+1,1))
    return temp

def knight(s1,s2,x1,y1,occupied):
    temp = []
    i = (y1)*s1 + x1
    if i not in occupied:
       # 1 up/down 2 left
        if i%s1>1: #2 left
            if i+s1 < s1*s2: #1up
                if i-2+s1 not in occupied:
                    temp.append(Edge(i,i-2+s1,1))
            if i-s1 >= 0: #1down
                if i-2-s1 not in occupied:
                    temp.append(Edge(i,i-2-s1,1))
        #1 up/down 2 right
        if i%s1<(s1-2): #2 right
            if i+s1 < s1*s2: #1up
                if i+2+s1 not in occupied:
                    temp.append(Edge(i,i+2+s1,1))
            if i-s1 >= 0: #1down
                if i+2-s1 not in occupied:
                    temp.append(Edge(i,i+2-s1,1))
        #1 left/right 2 up
        if i+2*s1 < s1*s2: #2 up
            if i%s1: #1 left
                if i-1+s1*2 not in occupied:
                    temp.append(Edge(i,i-1+s1*2,1))
            if (i+1)%s1: #1 right
                if i+1+s1*2 not in occupied:
                    temp.append(Edge(i,i+1+s1*2,1))
        #1 left/right 2 down
        if i-s1*2 >= 0: #2 down
            if i%s1: #1 left
                if i-1-s1*2 not in occupied:
                    temp.append(Edge(i,i-1-s1*2,1))
            if (i+1)%s1: #1 right
                if i+1-s1*2 not in occupied:
                    temp.append(Edge(i,i+1-s1*2,1))
        return temp

def app34(s1,s2,x1,y1,occupied):
    temp = []
    i = (y1)*s1 + x1
    if i%s1:
        if i-1 not in occupied:
            edge_list.append(Edge(i,i-1,1)) #left
    if i+s1 < s1*s2:
        if i+s1 not in occupied:
            edge_list.append(Edge(i,i+s1,1)) #up
    
        if i%s1:
            if i+s1-1 not in occupied:
                edge_list.append(Edge(i,i+s1-1,1)) #tl
    if i+2*s1 < s1*s2: #2 up
        if i%s1: #1 left
            if i-1+s1*2 not in occupied:
                edge_list.append(Edge(i,i-1+s1*2,1))
    if i%s1>1: #2 left
        if i+s1 < s1*s2: #1up
            if i-2+s1 not in occupied:
                edge_list.append(Edge(i,i-2+s1,1))
    return temp

if __name__ == '__main__':
    inpt = input().split(', ')
    try:
        s1, s2, x1, y1, piece = inpt
        s1, s2, x1, y1 = int(s1), int(s2), int(x1), int(y1)
    except:
        s1, s2, x1, y1, x2, y2, piece = inpt
        s1, s2, x1, y1, x2, y2 = int(s1), int(s2), int(x1), int(y1), int(x2), int(y2) 
        destv = y2*s1 + x2

    #Temp Variables
    cl = (y1)*s1 + x1 #current location; vertex position of piece 
    board = create_board(s1,s2) #initialize board
    edge_list = [Edge(cl,cl,0)]
    occupied = []
 
    n = int(input())
    for i in range(n):
        n1, n2 = input().split(', ')
        n1, n2 = int(n1), int(n2)
        vert = (n2)*s1 + n1
        occupied.append(vert)
        

    
    if piece == 'pawn':
        for i in pawn(s1,s2,x1,y1,cl, occupied):
            edge_list.append(i)
            
    elif piece == 'rook':
        for i in range(s1*s2):
            if i not in occupied:
                for j in rook(s1,s2,i%s1,i//s1,occupied):
                    edge_list.append(j)
                    
    elif piece == 'bishop':
        for i in range(s1*s2):
            if i not in occupied:
                for j in bishop(s1,s2,i%s1,i//s1,occupied):
                    edge_list.append(j)
                    # print(j.src,j.dest)
    
    elif piece == 'queen': #Combined rook and bishop
        for i in range(s1*s2):
            if i not in occupied:
                for j in rook(s1,s2,i%s1,i//s1,occupied):
                    edge_list.append(j)
                for j in bishop(s1,s2,i%s1,i//s1,occupied):
                    edge_list.append(j)
    
    elif piece == 'king':
        for i in range(s1*s2):
            if i not in occupied:
                for j in king(s1,s2,i%s1,i//s1,occupied):
                    edge_list.append(j)
    
    elif piece == 'knight':
        for i in range(s1*s2):
            if i not in occupied:
                for j in knight(s1,s2,i%s1,i//s1,occupied):
                    edge_list.append(j)
    
    elif piece == 'app34':
        for i in range(s1*s2):
            if i not in occupied:
                for j in app34(s1, s2, i%s1, i//s1, occupied):
                    edge_list.append(j)
    
    
    for edge in edge_list:
        board.add_directed_edge(edge.src, edge.dest, edge.cost)
    board.compute_shortest_path()
    
    if len(inpt) == 5:
        print_board(board,cl)
    else:
        try:
            
            topl = cl+s1*(s2-y1-1) #Vertex for promotion
            dist1 = board.get_shortest_path(cl, topl)[0]
            
            #Initialize
            edge_list = [Edge(topl,topl,0)]
            edge_list2 = [Edge(topl,topl,0)]
            new_board = create_board(s1,s2)
            new_board2 = create_board(s1,s2)
            
            for i in range(s1*s2):
                if i not in occupied:
                    for j in knight(s1,s2,i%s1,i//s1,occupied):
                        edge_list.append(j)
                    for j in rook(s1,s2,i%s1,i//s1,occupied):
                        edge_list2.append(j)
                    for j in bishop(s1,s2,i%s1,i//s1,occupied):
                        edge_list2.append(j)
            for edge in edge_list:
                new_board.add_directed_edge(edge.src, edge.dest, edge.cost)
            new_board.compute_shortest_path()
            try:
                dist2 = new_board.get_shortest_path(topl,destv)[0]
            except:
                dist2 = 999999
            for edge in edge_list2:
                new_board2.add_directed_edge(edge.src, edge.dest, edge.cost)
            new_board2.compute_shortest_path()   
            try:
                dist3 = new_board2.get_shortest_path(topl,destv)[0]
            except:
                dist3 = 999999
            if dist2 == dist3 and dist2 == 999999:
                print(-1)
            else:
                print(min(dist1+dist2,dist1+dist3))
            
        except:
            print(-1)