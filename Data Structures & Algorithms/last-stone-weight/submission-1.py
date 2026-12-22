class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        left = stones
        while len(left)>1:
            left.sort()
            y,x = left.pop(), left.pop()
            if x == y:
                continue
            elif x<y:
                left.append(y-x)
        return left[0] if len(left) == 1 else 0