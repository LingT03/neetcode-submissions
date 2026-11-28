class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        bank = {}

        for i, num in enumerate(nums):
            diff = target - num
            if diff in bank:
                return [bank[diff], i]
            else: 
                bank[num] = i