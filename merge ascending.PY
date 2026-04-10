# constraints  :  0 <= len(arr1),len(arr2) <= (10)**5 
# the given two array will be sorted in ascending order
# arr1=[1,3,5,5]            arr2=[0,1,1,1,10]
# resultant arr=[0,1,1,1,1,3,5,5,10]


#wap to merge the given two ascending sorted array in ascending array
def createint():
    print("enter the elements into the array to be created:")
    array=[]
    while True:
        try:
            n=int(input("enter the val1: "))
            array.append(n)
        except Exception as e:
            return array
def mergeasc(arr1,arr2):
    i,j=0,0
    res=[]
    n1,n2=len(arr1),len(arr2)
    
    for k in range(0,(n1+n2)):
        if i<n1 and j<n2:
            if arr1[i] < arr2[j]:
                res.append(arr1[i])
                i+=1
            else:
                res.append(arr2[j])
                j+=1
        else:
            if i<n1:
                res.append(arr1[i])
                i+=1
            elif j<n2:
                res.append(arr2[j])
                j+=1
    return res       
print("enter the array 1: ")
arr1=createint()
print("enter array 2: ")
arr2=createint()
res=mergeasc(arr1,arr2)
print("array1: " ,arr1)
print("array2: " ,arr2)
print("merged array",res)


