class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
        n = len(s)
        parent = list(range(n))
        
        def find(x: int) -> int:
            while parent[x] != x:
                parent[x] = parent[parent[x]]  # Path compression
                x = parent[x]
            return x

        # 1. Union all connected indices
        for a, b in pairs:
            root_a, root_b = find(a), find(b)
            if root_a != root_b:
                parent[root_b] = root_a

        # 2. Group characters by their connected component root
        components = defaultdict(list)
        for i, char in enumerate(s):
            components[find(i)].append(char)

        # 3. Sort characters in descending order to pop the smallest in O(1)
        for root in components:
            components[root].sort(reverse=True)

        # 4. Reconstruct the lexicographically smallest string
        result = []
        for i in range(n):
            root = find(i)
            result.append(components[root].pop())

        return "".join(result)