arr = list(map(int , input("Enter an Binary Array: ").split()))
count = 0
max = 0
n  = len(arr)
for i in range(n):
   if arr[i] == 1:
      count+=1
      if count > max:
         max = count
   else:
      count = 0
print(max)
