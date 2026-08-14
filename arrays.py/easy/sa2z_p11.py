class Solution:
    def maxOnes(self , a):
        count = 0
        max = 0
        for i in range(len(a)):
            if a[i] == 1:
                count+=1
                if count > max:
                    max = count
            else:
                count = 0
        return max
    
sol = Solution()
a = [1,0,1,1,0,1,1,1]
r = sol.maxOnes(a)
print(r)