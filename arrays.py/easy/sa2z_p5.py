class Solution:
    def leftRotate(self,a,n):
        temp  = a[0]
        for i in range(1,n):
            a[i-1] = a[i]
        a[n-1] = temp
        return a
if __name__ == "__main__":
    a = [1,2,3,4,5]
    n = len(a)
    sol =Solution()
    r = sol.leftRotate(a,n)
    print(a)