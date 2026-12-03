class Solution:
    def sortItems(self, n: int, m: int, group: list[int], beforeItems: list[list[int]]) -> list[int]:
        # 1. Assign unique group IDs to ungrouped (-1) items
        group_id = m
        for i in range(n):
            if group[i] == -1:
                group[i] = group_id
                group_id += 1

        # 2. Build item-level and group-level dependency graphs
        item_graph = defaultdict(list)
        item_indegree = [0] * n
        
        group_graph = defaultdict(list)
        group_indegree = [0] * group_id

        for curr in range(n):
            for prev in beforeItems[curr]:
                item_graph[prev].append(curr)
                item_indegree[curr] += 1
                
                if group[prev] != group[curr]:
                    group_graph[group[prev]].append(group[curr])
                    group_indegree[group[curr]] += 1

        # Helper for Kahn's Topological Sort
        def topo_sort(graph: dict, indegree: List[int], total_nodes: int) -> List[int]:
            queue = deque(node for node in range(total_nodes) if indegree[node] == 0)
            order = []
            
            while queue:
                curr = queue.popleft()
                order.append(curr)
                for nxt in graph[curr]:
                    indegree[nxt] -= 1
                    if indegree[nxt] == 0:
                        queue.append(nxt)
                        
            return order if len(order) == total_nodes else []

        # 3. Sort groups and items independently
        group_order = topo_sort(group_graph, group_indegree, group_id)
        item_order = topo_sort(item_graph, item_indegree, n)

        if not group_order or not item_order:
            return []

        # 4. Group sorted items together and assemble according to group_order
        grouped_items = defaultdict(list)
        for item in item_order:
            grouped_items[group[item]].append(item)

        result = []
        for grp in group_order:
            result.extend(grouped_items[grp])

        return result