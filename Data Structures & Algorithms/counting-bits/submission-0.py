class Solution:
    def countBits(self, n: int) -> List[int]:
        result = []
        for n in range(n+1):
            counts = 0
            while n:
                counts = counts+ (n&1)
                n = n >> 1
            result.append(counts)
        return result