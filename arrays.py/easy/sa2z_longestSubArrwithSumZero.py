class Solution:
    def subArray(self, arr):
        # code here
        left = 0 
        right = 1
        arrSum = 0
        maxLength = 0
        while right <= len(arr):
            arrSum = sum(arr[left:right])
            
            if arrSum == 0:
                maxLength = max(maxLength,right-left)
            right += 1
            
        
            
        return maxLength
sol = Solution()
print(sol.subArray([15, -2, 2, -8, 1, 7, 10, 23]))