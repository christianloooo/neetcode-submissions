class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        r = [0] * len(temperatures)
        stack = []

        for i, t in enumerate(temperatures):
            while stack and stack[-1][-1] < t:
                tempi, tempt = stack.pop()
                r[tempi] = i-tempi
            stack.append((i, t))
        return r
