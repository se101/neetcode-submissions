class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        numSet = set(nums)
        i = 0
        print(numSet)
        numSet = sorted(numSet)
        for n in numSet:
            nums[i] = n
            i+=1
        return len(numSet)