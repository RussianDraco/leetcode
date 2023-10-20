from collections import defaultdict

class Graph:
    def __init__(self, edges, num):
        self.graph = defaultdict(list)
        self.V = num
        for e in edges:
            self.graph[e[1]].append(e[0])

    def topolSortUtil(self, v, visited, stack, cycle_check):
        visited[v] = True
        cycle_check[v] = True

        for i in self.graph[v]:
            if visited[i] == False:
                if self.topolSortUtil(i, visited, stack, cycle_check):
                    return True
            elif cycle_check[i]:
                return True

        cycle_check[v] = False
        stack.append(v)
        return False

    def topolSort(self):
        visited = [False] * self.V
        cycle_check = [False] * self.V
        stack = []

        for i in range(self.V):
            if visited[i] == False:
                if self.topolSortUtil(i, visited, stack, cycle_check):
                    return []

        return stack[::-1]

class Solution:
    def findOrder(self, numCourses, prerequisites):
        return Graph(prerequisites, numCourses).topolSort()