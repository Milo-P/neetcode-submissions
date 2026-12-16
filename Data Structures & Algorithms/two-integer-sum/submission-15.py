class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        num_count = {}
        
        for i in range(len(nums)):
            num_count[nums[i]] = i

        for i in range(len(nums)):
            index_two = num_count.get((target - nums[i]), -1)
            if index_two != -1 and index_two != i:
                return [i, index_two]