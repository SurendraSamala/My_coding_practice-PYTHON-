def sort_list(a):
    n=len(a)
    for i in range(n):
        for j in range(n-i-1):
            if(a[j]>a[j+1]):
                a[j],a[j+1]=a[j+1],a[j]
    return a 
a=[90,678,23,564,123,890,453]  
print(sort_list(a))        
