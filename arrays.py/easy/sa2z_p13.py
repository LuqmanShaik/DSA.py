

#optimal 


class Solution():
    def subArray(self,a,k):
        n = len(a)
        maxLen = 0
        left = 0
        right = 0 
        sum = 0 
        while right < n:
            while left < right and sum >  k:
                sum -= a[left]
                left +=1
            if sum == k:
                maxLen = max(maxLen , right - left + 1)
                
            if right < n:
                sum += a[right]
            right +=1
            
        return maxLen   
s = Solution()
a = [1,2,4,5,3,1,2]
k = 6
r = s.subArray(a,k)
print(r)