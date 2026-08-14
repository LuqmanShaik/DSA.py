def isArraySorted(a,n):
    for i in range(1,n):
        if a[i] < a[i-1]:
            return False
    return True
a = [4,1,2]
n = len(a)
print(isArraySorted(a,n))
