#write a code  to use a sort() sort numbers in ascending order
'''numbers=[64,34,25,12,22,11,1]
numbers.sort()
print("sorted numbers:",numbers)'''

'''#sorted method
numbers=[64,34,25,12,22,11,1]
result=sorted(numbers)
print("sorted numbers:",result)'''


#write a code to use sort() in descendng order
'''names=['ramu','janu','nandu','daniel','sarah','bharath']
names.sort()
print(names)
names.sort(reverse=True)
print(names)'''


'''students=[("rahul",85),("anjali",92),("vikram",45),("sneha",88)]
sort_by_name=sorted(students,key=lambda x:x[0])
sort_by_marks_desc=sorted(students,key=lambda x:x[1],reverse=True)
print(sort_by_name)
print(sort_by_marks_desc)'''


'''languages=["python","java","c","c++","javascript","go","ruby"]
sortedlength=sorted(languages,key=len)
languages.sort(key=len)
print(languages)'''


'''#syntax of lambda function
lambda arguments:expression
lambda x:x+10
lambda a,b:a*b
lambda s:s.upper()
lambda x:"even" if x%2==0 else "odd"'''


'''addnum=lambda x:x+10
print(addnum(1000))'''

'''mul=lambda a,b:a*b
print(mul(10,25))'''

'''up=lambda s:s.upper()
print(up("vijay chandra"))'''

'''evenodd=lambda x:"even" if x%2==0 else"odd"
print(evenodd(11))'''

'''#bubble sort implementation
arr=list(map(int,input("enter numbers separated by space:").split()))
n=len(arr)
for i in range(n):
    for j in range(0, n-i-1):
        if arr[j]>arr[i]:
            arr[j],arr[j+1]=arr[j+1],arr[j]
print("sorted array is:",arr)
result=" ".join(map(str,arr))
print(result)'''


#selection sort implementation
arr=list(map(int,input("enter numbers separated by space:").split()))
n=len(arr)
for i in range(n-1):
    min_index=i
    for j in range(i+1,n):
        if arr[j]<arr[min_index]:
            min_index=j
    arr[i],arr[min_index]=arr[min_index],arr[i]
print("sorted array:",arr)



























