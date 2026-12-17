class Solution:
    def climbStairs(self, n: int) -> int:
        #if n <= 2:
        #    return n
#
        #a, b = 1, 2
#
        #for _ in range(3, n+1):
        #    a, b = b, a + b
        #return b
        memo = {}
        for i in range(0, n+1):
            if i > 1:
                memo[i] = memo[i-1] + memo[i-2]
            elif i == 1 or i == 0:
                memo[i] = 1
        return memo[n]
            