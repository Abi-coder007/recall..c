name = {} # it is an empty dictionary
print(name)
print(type(name))
students = {
    "name":"abi",
    "age":22,
    "gender":"male",
    "address":"xyz"
}
print(students)
print(students.keys()) # accessing the keys
print(students.values()) #accesing the values

'''
o/p

{}
<class 'dict'>
{'name': 'abi', 'age': 22, 'gender': 'male', 'address': 'xyz'}
dict_keys(['name', 'age', 'gender', 'address'])
dict_values(['abi', 22, 'male', 'xyz'])

'''