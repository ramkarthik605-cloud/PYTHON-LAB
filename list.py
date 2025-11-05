my_list=[1,2,"Hello",True]
print("First element:",my_list[3])

list_a = ["Akira","Nandan",4653,317,16735]
list_b = ["Jyothish",1364,4919,5989,3237]

list_a.append(list_b)
print(list_a)

list_a.insert(1,"Madhu")
print(list_a)

list_a.remove(317)
print(list_a)


list_1 = [10,20,30]
list_2 = [40,50]
list=list_1+list_2
print(list)
list_1.reverse()
print(list_1)
print(list_2[::-1])

numbers=[3,1,4,1,5,9,2]
numbers.sort()
print(numbers)
print(numbers[::-1])
print(numbers.count(1))
print(numbers.index(5))

squares = [x**2 for x in range(1,11)]
print(squares)
print(squares[::-1])
