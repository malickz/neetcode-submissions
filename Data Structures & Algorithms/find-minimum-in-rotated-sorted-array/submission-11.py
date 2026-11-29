class Solution:
    def findMin(self, nums: List[int]) -> int:
        left = 0
        right = len(nums) - 1

        # Narrow the search window until left and right meet on the minimum element
        while left < right:
            mid = (left + right) // 2

            if nums[mid] > nums[right]:
                # Mid is in the higher left sorted half, so the rotation pivot
                # (minimum) must lie strictly to the right of mid
                left = mid + 1
            else:
                # The range [mid, right] is sorted, meaning the minimum is either
                # nums[mid] itself or sits to its left; keep mid in the window
                right = mid

        # left == right, pointing directly at the minimum element
        return nums[left]