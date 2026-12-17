from re import finditer
from typing import List


class Solution:
    def maxActiveSectionsAfterTrade(self, s: str, queries: List[List[int]]) -> List[int]:
        active = s.count('1')
        starts, ends = [], []
        for match in finditer(r'0+', s):
            starts.append(match.start())
            ends.append(match.end())

        m = len(starts)
        if m < 2:
            return [active] * len(queries)

        lengths = [end - start for start, end in zip(starts, ends)]
        gains = [lengths[i] + lengths[i + 1] for i in range(m - 1)]
        table = [gains]
        half = 1
        while 2 * half <= len(gains):
            prev = table[-1]
            table.append(list(map(max, prev, prev[half:])))
            half *= 2

        # At each position, store the index of the most recent zero-run start.
        run_at = [-1] * len(s)
        stop = len(s)
        for i in range(m - 1, -1, -1):
            start = starts[i]
            run_at[start:stop] = [i] * (stop - start)
            stop = start

        answer = []
        for left, right in queries:
            first = run_at[left] + (s[left] == '1')
            last = run_at[right] - 1
            if first > last:
                answer.append(active)
                continue

            cut_left = max(0, left - starts[first])
            cut_right = max(0, ends[last + 1] - right - 1)
            if first == last:
                best = gains[first] - cut_left - cut_right
            else:
                best = max(gains[first] - cut_left, gains[last] - cut_right)
                count = last - first - 1
                if count:
                    level = count.bit_length() - 1
                    row = table[level]
                    best = max(best, row[first + 1], row[last - (1 << level)])

            answer.append(active + best)

        return answer