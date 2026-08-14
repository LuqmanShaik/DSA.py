class Solution:
    def reverse(self,a,start,end):
        while start < end:
            a[start] , a[end] = a[end] ,a[start]    
            start +=1
            end -=1    
    def leftRotateByK(self,a,k,dir):
        n = len(a)
        if n==0 or k==0:
            return a
        k =k%n
        
        if dir == "right":
            self.reverse(a,0,n-1)
            self.reverse(a,0,k-1)
            self.reverse(a,k,n-1)
            
        elif dir == "left":
            self.reverse(a,0,k-1)
            self.reverse(a,k,n-1)
            self.reverse(a,0,n-1)
        return a
        
sol = Solution()
a = [1,2,3,4,5]
k=2
dir = "right"
r = sol.leftRotateByK(a,k,dir)
print(r)