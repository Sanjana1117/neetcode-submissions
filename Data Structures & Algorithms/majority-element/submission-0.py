class Solution:
    def majorityElement(self, nums: List[int]) -> int:

        n = len(nums)
        freq = {}

        for i in range(len(nums)):
            if nums[i] in freq:
                freq[nums[i]] += 1
            else:
                freq[nums[i]] = 1

        for i in range(len(nums)):
            if freq[nums[i]] > n/2:
                return nums[i]

        return None



        