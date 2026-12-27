class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        left, right = 0,0
        minsum, output = 0, float("inf")
        while right < len(nums) or minsum >= target:
            #print("minsum:", minsum, "left:", left, "right:", right, "output:", output)
            if minsum<target:
                minsum += nums[right]
                right+=1
            else:
                output = min(output, right-left)
                minsum -= nums[left]
                left+=1
        return output if output != float("inf") else 0
                    