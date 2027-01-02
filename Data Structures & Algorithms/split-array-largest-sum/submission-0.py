class Solution:
    def splitArray(self, nums: List[int], k: int) -> int:
        def canSplit(largest):
            subarray = 0
            curSum = 0
            for n in nums:
                curSum += n
                if curSum > largest:
                    subarray += 1
                    curSum = n
            return subarray + 1 <= k

        left, right = max(nums), sum(nums)
        res = right
        while left<=right:
            middle = (left+right)//2
            if canSplit(middle):
                res = middle
                right = middle-1
            else:
                left = middle+1
        return res