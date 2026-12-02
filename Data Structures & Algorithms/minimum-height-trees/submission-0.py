from collections import defaultdict
from typing import List

class Solution:
    def findMinHeightTrees(self, n: int, edges: List[List[int]]) -> List[int]:
        # Base case: 1 or 2 nodes are already the centroids
        if n <= 2:
            return list(range(n))

        # Build the adjacency list
        graph = defaultdict(set)
        for u, v in edges:
            graph[u].add(v)
            graph[v].add(u)

        # Initialize the first layer of leaves (nodes with degree 1)
        leaves = [node for node in range(n) if len(graph[node]) == 1]

        # Trim leaves layer by layer until <= 2 nodes remain
        remaining_nodes = n
        while remaining_nodes > 2:
            remaining_nodes -= len(leaves)
            new_leaves = []

            for leaf in leaves:
                # A leaf has only one neighbor
                neighbor = graph[leaf].pop()
                graph[neighbor].remove(leaf)

                # If the neighbor is now a leaf, add it to the next layer
                if len(graph[neighbor]) == 1:
                    new_leaves.append(neighbor)

            leaves = new_leaves

        return leaves