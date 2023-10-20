from collections import defaultdict, deque
class Graph:
    def __init__(self, edges):
        for i in range(len(edges)):
            edges[i] = [edges[i][0] - 1, edges[i][1] - 1]

        self.V = len(edges)
        self.edges = edges
        self.graph = defaultdict(list)
        for e in edges:
            self.graph[e[0]].append(e[1])
            self.graph[e[1]].append(e[0])
        self.cyclicVs = []

    def correctCheck(self, edgs):
        adjs = defaultdict(list)
        for e in edgs:
            adjs[e[0]].append(e[1])
            adjs[e[1]].append(e[0])

        #if len(adjs) != self.V:
        #    return False

        seen = [False] * self.V
        q = deque()

        q.append(0)

        while q:
            v = q.popleft()

            if seen[v]:
                continue

            seen[v] = True

            for a in adjs[v]:
                if not seen[a]:
                    q.append(a)

        if False in seen:
            return False
        return True

    def isCyclicUtil(self, v, visited, parent):
        visited[v] = True

        for i in self.graph[v]:
            if visited[i] == False:
                if (self.isCyclicUtil(i, visited, v)):
                    if not i in self.cyclicVs: self.cyclicVs.append(i)
                    return True
            elif parent != i:
                if not i in self.cyclicVs: self.cyclicVs.append(i)
                return True

        return False

    def isCyclic(self):
        visited = [False] * (self.V)

        for i in range(self.V):
            if visited[i] == False:
                if (self.isCyclicUtil(i, visited, -1)) == True:
                    if not i in self.cyclicVs: self.cyclicVs.append(i)
                    return True

        return False

    def solve(self):
        self.isCyclic()

        for e in self.edges[::-1]:
            if e[0] in self.cyclicVs and e[1] in self.cyclicVs:
                newEs = self.edges.copy()
                newEs.remove(e)
                if not self.correctCheck(newEs):
                    continue
                return [e[0] + 1, e[1] + 1]

class Solution:
    def findRedundantConnection(self, edges):
        return Graph(edges).solve()

        