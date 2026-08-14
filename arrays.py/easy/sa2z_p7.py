class Solution:
    def moveZeroes(self,a):
        n = len(a)
        temp = 0
        for i in range(n):
            if a[i]!= 0:
                a[temp] = a[i]                
                temp +=1
        for i in range(temp,n):
            a[i] = 0
        return a
sol = Solution()
a = [1,0,12,3,0,4]
r = sol.moveZeroes(a)
print(r)