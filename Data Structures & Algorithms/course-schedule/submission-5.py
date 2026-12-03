class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        adj = collections.defaultdict(set)
        for u, v in prerequisites:
            adj[u].add(v)
        
        loop = set()
        def dfs(course):
            if course in loop:
                return False
            if not adj[course]:
                return True
            loop.add(course)
            
            for nei in adj[course]:
                if not dfs(nei):
                    return False
            
            loop.remove(course)
            adj[course].clear()
            return True
        
        print(adj)
        for course in range(numCourses):
            if not dfs(course):
                return False
        
        return True