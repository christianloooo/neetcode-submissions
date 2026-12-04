class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        r = [0] * len(temperatures)
        stack = []

        for i, t in enumerate(temperatures):
            while stack and stack[-1][-1] < t:
                i1, t1 = stack.pop()
                r[i1] = i - i1
            stack.append((i, t))
        return r
