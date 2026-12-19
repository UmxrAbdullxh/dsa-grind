class Solution:
    def singleNonDuplicate(self, nums: List[int]) -> int:
        l, r = 0, len(nums) - 1
        while l <= r:
            mid = (l+r) // 2
            left_same = mid - 1 >= 0 and nums[mid-1] == nums[mid]
            right_same = mid + 1 < len(nums) and nums[mid+1] == nums[mid]
            ans = not left_same and not right_same
            if ans:
                return nums[mid]
            elif left_same:
                if (mid%2 == 0):
                    r = mid - 1
                else:
                    l = mid + 1
            elif right_same:
                if (mid%2 == 0):
                    l = mid + 1
                else:
                    r = mid - 1
        