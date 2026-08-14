class Solution(object):
    def shuffle(self, a, n):
        """
        :type nums: List[int]
        :type n: int
        :rtype: List[int]
        """
        
        s = len(a)
        ans = [0]*s
         
        for i in range(s):
            if i < n:
                ans[2*i] = a[i]
            else:
                ans[2*(i-n) + 1] = a[i]
        return ans
    
sol = Solution()
print(sol.shuffle([2,5,1,3,4,7], 3))

k = 4
start = 0
end = k










class Solution(object):
    def shuffle(self, a, n):
        """
        :type nums: List[int]
        :type n: int
        :rtype: List[int]
        """
        s = len(a)
        i = 1
        while i < n:
            a[n] , a[i] = a[i] , a[n]
            i+=1
            
        return a
sol = Solution()
print(sol.shuffle([1,2,3,4,5,6,7,8], 4))