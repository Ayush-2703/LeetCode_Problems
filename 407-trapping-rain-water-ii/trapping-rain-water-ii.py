from heapq import heapify, heappop, heappush


class Solution:
    def trapRainWater(self, heightMap: list[list[int]]) -> int:
        rows, cols = len(heightMap), len(heightMap[0])
        if rows < 3 or cols < 3:
            return 0
        width = cols + 2
        size = (rows + 2) * width
        grid = [-1] * size
        for row, heights in enumerate(heightMap, 1):
            start = row * width + 1
            grid[start:start + cols] = heights
        boundary = [row * width + col for row in (1, rows) for col in range(1, cols + 1)]
        boundary.extend(row * width + col for row in range(2, rows) for col in (1, cols))
        heap = [grid[index] * size + index for index in boundary]
        for index in boundary:
            grid[index] = -1
        heapify(heap)
        offsets = (-1, 1, -width, width)
        water = 0
        while heap:
            level, index = divmod(heappop(heap), size)
            flood = [index]
            while flood:
                index = flood.pop()
                for offset in offsets:
                    neighbor = index + offset
                    height = grid[neighbor]
                    if height < 0:
                        continue
                    grid[neighbor] = -1
                    if height <= level:
                        water += level - height
                        flood.append(neighbor)
                    else:
                        heappush(heap, height * size + neighbor)
        return water