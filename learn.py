vis=set()

def dfs(node):
    if node in vis:
        return
    vis.add(node)
    for nei in graph[node]:
        dfs(nei)
dfs(0)




from collections import deque
queue =deque([0])
vis={0}
while queue:
    node=queue.popleft()
    for nei in graph[node]:
        if nei not in vis:
            vis.add(nei)
            queue.append(nei)
