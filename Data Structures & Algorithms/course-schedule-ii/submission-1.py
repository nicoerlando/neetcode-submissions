class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        
        preMap = defaultdict(list)
        for crs, pre in prerequisites:
            preMap[crs].append(pre)

        visit, cycle = set(), set()
        result = []

        def dfs(crs):
            if crs in visit:
                return

            if crs in visit:
                return True

            if crs in cycle:
                return False

            cycle.add(crs)
            for pre in preMap[crs]:
                if dfs(pre) == False:
                    return False

            cycle.remove(crs)
            visit.add(crs)
            result.append(crs)
            return 

        for i in range(numCourses):
            if dfs(i) == False:
                return []

        return result


            
        