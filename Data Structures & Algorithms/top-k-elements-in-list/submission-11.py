class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        num_count = {} # number : count
        frequency = [[] for _ in range(len(nums))]

        # Add all num:count pairs to hash map
        for num in nums:
            num_count[num] = num_count.get(num, 0) + 1

        # Flip hash map, accessing most frequently occuring elements
        for num, count in num_count.items():
            # print(num, count)
            frequency[count - 1].append(num)

        # print(frequency)

        res = []
        for count in range(len(frequency), 0, -1):
            for num in frequency[count - 1]:
                res.append(num)
                if len(res) >= k:
                    return res

        return res 

