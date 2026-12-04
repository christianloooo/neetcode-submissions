class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        r = [0] * len(temperatures)
        stack = []

        for i, t in enumerate(temperatures):
            while stack and stack[-1][0] < t:
                stackt, stacki = stack.pop()
                r[stacki] = i - stacki
            stack.append((t, i))
        return r