class Solution:
    def missingNumber(self,a):
       
        sum = 0
        for i in range(len(a)):
            sum += a[i]
            
        n = len(a)+1   
        missing = n*(n+1) // 2 - sum
        return missing
sol  = Solution()
a = [1,2,3,5]
r=sol.missingNumber(a)
print(r)
