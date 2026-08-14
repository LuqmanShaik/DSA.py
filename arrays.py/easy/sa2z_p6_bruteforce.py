class Solution:
    def leftRotateByk(self, a,k, n):
        ans = [0] *n
        for i in range(k,n):
            
            ans[i-k] = a[i]
        for i in range(k):
            
            ans[n-k+i] = a[i]
        return ans
if __name__ == "__main__":
    a = [1,2,3,4,5]
    n = len(a)
    k = 2
    sol = Solution()
    r = sol.leftRotateByk(a,k,n)
    print(r)