class Solution:
    def calcEquation(self, equations: List[List[str]], values: List[float], queries: List[List[str]]) -> List[float]:
        links = defaultdict(set)
        for i in range(len(equations)):
            links[equations[i][0]].add((equations[i][1], values[i]))
            links[equations[i][1]].add((equations[i][0], 1.0/values[i]))

        visited = set()
        res = []
        for i in queries:
            if i[0] not in links or i[1] not in links:
                res.append(-1)
                continue
            heap = deque()
            visited.clear()
            heap.append((i[0],1))
            target = i[1]
            hit = False
            while heap and hit == False:
                cur = heap.popleft()
                visited.add(cur[0])
                if cur[0] == target:
                    res.append(cur[1])
                    hit = True
                    break
                
                for branch in links[cur[0]]:
                    if branch[0] not in visited:
                        heap.append((branch[0], branch[1]*cur[1]))

            if hit == True:
                continue
            else:
                res.append(-1.0)
        
        return res
