class Solution:
    def firstMissingPositive(self, nums: List[int]) -> int:
        for i in range(1,len(nums)+2): # if the array has n elements, the answer must be in the range [1, n + 1]
            if nums.count(i)==0:
                return i
            