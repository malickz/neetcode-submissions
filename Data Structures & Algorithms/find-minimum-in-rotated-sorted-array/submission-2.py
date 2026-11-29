import math
class Solution:
    def findMin(self, nums: List[int]) -> int:
        left = 0
        right = len(nums) -1
        min_n = math.inf
        while left <= right:
            mid = (left + right) // 2
            min_n = min(min_n, nums[mid])

            if nums[mid] >= nums[right]:
                left = mid + 1
            else:
                right = mid - 1

        return -1 if min_n is math.inf else min_n

