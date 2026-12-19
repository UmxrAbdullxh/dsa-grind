class Solution:
    def search(self, nums: List[int], target: int) -> bool:
        nums = list(set(nums))
        l, r = 0, len(nums)-1
        while l <= r:
            mid = (l+r) // 2
            if nums[mid] == target:
                return True
            if nums[l] <= nums[mid]: # left half sorted
                if nums[l] <= target < nums[mid]: # in the left range
                    r = mid - 1
                else:
                    l = mid + 1
            else: # right half sorted
                if nums[mid] < target <= nums[r]:
                    l = mid + 1
                else:
                    r = mid -1
        return False
