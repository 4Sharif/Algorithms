class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        count = 0
        res = nums[0]

        for num in nums:
            if num == res:
                count += 1
            elif num != res and count >= 1:
                count -= 1
            else:
                res = num
                count += 1

        return res