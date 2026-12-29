class Solution:
    def shipWithinDays(self, weights: List[int], days: int) -> int:
        left, right = max(weights), sum(weights)
        least = right
        while left<=right:
            middle = (left+right)//2
            totalDays, temp = 0, 0
            #print("**** middle ****", middle)
            for weight in weights:
                temp += weight
                #print("temp: ", temp)
                if temp>middle:
                    temp = weight
                    totalDays+=1
                    #print("total days: ", totalDays)
            if temp:
                totalDays+=1
            if totalDays<=days:
                least = min(least, middle)
                right = middle-1
            else:
                left = middle+1
        return least