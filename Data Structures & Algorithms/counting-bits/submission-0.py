class Solution:
    def countBits(self, n: int) -> List[int]:
        res = [0]
        for i in range(1,n+1):
            val = i
            count = 0
            while val:
                count+=1
                val &= (val-1)
            res.append(count)
        return res