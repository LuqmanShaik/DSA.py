def secondLargest(a,n):
    if n < 2:
        return -1
                
    largest = float('-inf')
    seclargest = float("-inf")
    for i in range(n):
        if a[i] > largest:
            seclargest = largest
            largest = a[i]
        elif a[i] > seclargest and a[i] != largest:
            seclargest = a[i]
    return seclargest

def secondSmallest(a,n):
    if n < 2:
        return -1
    
    smallest = float('inf')
    secsmallest = float('inf')
    
    
    for i in range(n):
        if a[i] < smallest:
            secsmallest = smallest
            smallest = a[i]
        elif a[i] < secsmallest and a[i] != smallest:
            secsmallest = a[i]
    return secsmallest

if __name__ == "__main__":
    a= [1]
    n = len(a)
    secL = secondLargest(a,n)
    secS = secondSmallest(a,n)
    print("Second Smallest: " , secS)
    print("SecondLargest: " , secL)