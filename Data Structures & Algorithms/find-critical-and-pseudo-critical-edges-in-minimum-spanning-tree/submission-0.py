class Solution:
    def findCriticalAndPseudoCriticalEdges(self, n: int, edges: List[List[int]]) -> List[List[int]]:
        tree = defaultdict(set)
        dic = {}
        for i in edges: #Building an adjacancy tree
                tree[i[0]].add((i[2], i[1]))
                tree[i[1]].add((i[2], i[0]))

        for i in range(len(edges)): #Building a referance between edges and original place
            e = edges[i]
            dic[tuple(e)] = i
            dic[(e[1], e[0], e[2])] = i



        def prims(force, reject):
            heap = []
            visited = set()
            weight = 0

            if force == -1 and reject == -1:
                heap = [(0,0)]
                while heap and len(visited) < n:
                    cur = heapq.heappop(heap)
                    node = cur[1]
                    if node in visited: continue
                    visited.add(node)
                    weight += cur[0]

                    for branch in tree[node]:
                        if branch[1] in visited:
                            continue
                        heapq.heappush(heap, branch)
                return weight if len(visited) == n else float('inf')

            if force != -1:
                visited.add(edges[force][0])
                visited.add(edges[force][1])
                weight += edges[force][2]
                for branch in tree[edges[force][0]]:
                        if branch[1] in visited:
                            continue
                        heapq.heappush(heap, branch)

                for branch in tree[edges[force][1]]:
                        if branch[1] in visited:
                            continue
                        heapq.heappush(heap, branch)

                while heap and len(visited) < n:
                    cur = heapq.heappop(heap)
                    node = cur[1]
                    if node in visited: continue
                    visited.add(node)
                    weight += cur[0]

                    for branch in tree[node]:
                        if branch[1] in visited:
                            continue
                        heapq.heappush(heap, branch)
                return weight if len(visited) == n else float('inf')

            else:
                heap = [(0,0)]
                avoid = set()
                avoid.add(tuple(edges[reject]))
                avoid.add((edges[reject][1], edges[reject][0], edges[reject][2]))

                while heap and len(visited) < n:
                    cur = heapq.heappop(heap)
                    node = cur[1]
                    if node in visited: continue
                    visited.add(node)
                    weight += cur[0]

                    for branch in tree[node]:
                        if branch[1] in visited or (node, branch[1], branch[0]) in avoid or (branch[1], node, branch[0]) in avoid:
                            continue
                        heapq.heappush(heap, branch)
                return weight if len(visited) == n else float('inf')



        base = prims(-1, -1)
        critical = set()
        sudo = set()
        useless = set()
        for i in range(len(edges)):
            forc = prims(i, -1)
            if forc > base:
                useless.add(i)
            else:
                rej = prims(-1, i)
                if rej == base:
                    sudo.add(i)

        for i in range(len(edges)):
            if i not in sudo and i not in useless:
                critical.add(i)

        res = [list(critical), list(sudo)]
        return res

        