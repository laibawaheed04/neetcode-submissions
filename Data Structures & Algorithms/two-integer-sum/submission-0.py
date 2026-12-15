class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        for i in range(len(nums)):
            complement = target - nums[i]
            updated_nums = nums[:i] + nums[i+1:]
            if complement in updated_nums:
                return [i , updated_nums.index(complement) + 1]
        return []