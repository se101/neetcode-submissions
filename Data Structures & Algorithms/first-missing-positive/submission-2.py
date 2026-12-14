class Solution:
    def firstMissingPositive(self, nums: List[int]) -> int:
        for i in range(1,len(nums)+2):
            if nums.count(i)==0:
                return i
            