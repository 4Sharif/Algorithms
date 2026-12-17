class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        enums = {}

        for i, num in enumerate(nums):
            diff = target - num
            if diff in enums:
                return [enums[diff], i]
            enums[num] = i