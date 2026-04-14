#            BREADTH - FIRST - SEARCH  (OPERATIONS ON QUEUE)

# BFS follows QUEUE Data Structures.
# BFS visits all the vertices throughout Graph.
# Randomly with the help of QUEUE.
# No Connection is required, we can visit the other Node also.

from collections import deque
graph={}
n=int(input("Enter No.Of Nodes:"))
for _ in range(n):
    u=input("Enter Start Node:")
    v=input("Enter End Node:")
    if u not in graph:
        graph[u]=[]
    if v not in graph:
        graph[v]=[]
    graph[u].append(v)
    graph[v].append(u)
    
start=input("Enter Traversal Starting Index:")
visited=set()
queue=deque()
queue.append(start)
visited.add(start)
print("BFS Traversal")
while queue:
    node=queue.popleft()
    print(node,end=' ')
    for adj in graph[node]:
        if adj not in visited:
            visited.add(adj)
            queue.append(adj)
        