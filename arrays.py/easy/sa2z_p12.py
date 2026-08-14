class Solution:
    def singleNumber(self ,a):
        res = 0
        for i in range(len(a)):
            res ^= a[i]
        return res
    
sol = Solution()
a = [4,1,2,1,2]
r = sol.singleNumber(a)
print(r)