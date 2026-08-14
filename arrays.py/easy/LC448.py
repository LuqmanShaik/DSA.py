class Solution:
    def missingNumber(self,a):
        set_a = set(a)
        mis = []
        max=a[0]
        for i in range(len(a)):
            if max<a[i]:
                max=a[i]
        for i in range(1,max):
            if i not in set_a:
                mis.append(i)
        return mis
sol = Solution()
print(sol.missingNumber([1,2,3,7,8]))