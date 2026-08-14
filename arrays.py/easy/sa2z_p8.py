class Solution():
    def linearSearch(self,a,num):
        n = len(a)
        for i in range(n):
            if a[i]==num:
                return i
        return -1

sol =Solution()
a = [1,2,3,4,5]
num = 4
r = sol.linearSearch(a,num)
print(r)