# wap to segregate duplicate and non duplicate and unique elements present in an array 
# duplicates = elements that occurs more than once
# non dupliactes = elements that occurs atleast once
# unique = elements that occurs only once
# arr = {1,22,-3,2,-3,1}
#   dup=[1,-3]      non dup=[1,22,-3,2]      unique = [22,2]
# tble elements           : 1,22,-3,2
# occurance of each num   : 3,1,3,1
# dictionary : it is a data structure , it stores the value in key:value format ,each pair of key value is called as an "item"
# Key: the unique value present in a dictionary ,key elements cannot be duplicated if tried to duplicated then the existing key's value will get replaced.
# reprensting dictionary : "{ }"
# strings are allowed to use in dictionary not list 
# mutable arguments are not allowed to be a key 
# value : it can be duplicated multiple keys can have the same values, any element can be passed as value
# len(dict_name) it returns a whole number it is used to count the num of itemd present in a given dict
# when to use dictionary? to maintain any occurance of an element , it helps to store information in "key-value" format

dic={101:"anjali" , 102:"raghu" , 103:"siya"}
print(dic)
dic[103]="ramu"
print(dic) 
dic={"abc":"p" , "bbc":"p"}

# wap to segregate duplicate and non duplicate and unique elements present in an array 
def createint():
    print("enter the elements into the array to be created")
    array=[]
    while True:
        try:
            n=int(input("enter the value: "))
            array.append(n)
        except Exception as e:
            return array 
        
def segreagation(arr):
    dict={}
    for i in range (0,len(arr)):
        if arr[i] in dict:
            dict[arr[i]] = dict[arr[i]] + 1
        else:
            dict[arr[i]] = 1

# segreagate dup , nondup , unique
    dup , nondup , unique =[] , [] ,[]
    for key ,val in dict.items():
        if val > 1:
            dup.append(key)
        if val >= 1:
            nondup.append(key)
        if val == 1:
            unique.append(key)
    return dup,nondup,unique

arr=createint()
print("the original array",arr)
resdup,resnondup,resunique=segreagation(arr)
print("duplicate: " ,resdup)
print("non duplicates" , resnondup)
print("unique: ",resunique)