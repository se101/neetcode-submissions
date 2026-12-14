class Solution:
    def firstMissingPositive(self, nums: List[int]) -> int:
        for i in range(1,100):
            if nums.count(i)==0:
                return i
            