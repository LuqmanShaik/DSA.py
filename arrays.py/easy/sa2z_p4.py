class Solution:
    def removeDuplicate(self,a,n):
        count = 0
        for i in range(1,n):
            if a[i] != a[count]:
                count+=1
                a[count] = a[i]
                
        return count +1
a = [1,1,2,2,3,3,4,4,4,5]
n = len(a)
s = Solution()
r = s.removeDuplicate(a,n)
print(r)
print(a[:r])