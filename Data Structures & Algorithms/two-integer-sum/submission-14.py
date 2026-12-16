class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        num_map = {}
        
        for i in range(len(nums)):
            num_map[nums[i]] = i

        for i in range(len(nums)):
            difference = target - nums[i]
            if difference in num_map:
                if num_map[difference] != i:
                    return [i, num_map[difference]]
