class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        lol = []
        nums.sort()
        for i, a in enumerate(nums):

            l,r = i+1, len(nums)-1
            while l < r:
                sum = a + nums[l] + nums[r]
                if sum > 0:
                    r -=1
                elif sum < 0:
                    l +=1
                else:
                    lol.append([a, nums[l], nums[r]])
                    l += 1
                    r -= 1
        return [list(x) for x in dict.fromkeys(map(tuple, lol))]
                    