class Solution:
    def unionOfArrays(self,a1,a2,n,m):
        i = 0
        j = 0
        ans = []
        while i<n and j<m:
            if a1[i] < a2[j]:
                if len(ans) == 0 or ans[-1]!=a1[i]:
                    ans.append(a1[i])
                i+=1
            elif a1[i] > a2[j]:
                if len(ans) == 0 or ans[-1]!=a2[j]:
                    ans.append(a2[j])
                j+=1
            else:
                if len(ans) == 0 or ans[-1]!=a1[i]:
                    ans.append(a1[i])
                i+=1
                j+=1
                
        while i <n:
            if len(ans) == 0 or ans[-1] != a1[i]:
                ans.append(a1[i])
            i+=1
        while j < m:
            
            if len(ans) == 0 or ans[-1] != a2[j]:
                ans.append(a2[j])
            j+=1
        return ans


sol = Solution()
a1 = [1,2,3,4,5]
n = len(a1)
a2 = [2,3,3,4,5,6]
m = len(a2)
r = sol.unionOfArrays(a1,a2,n,m)
print(r)