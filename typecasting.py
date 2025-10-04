name='Penguin'
age=15
is_student=True
Weight=38.5

print('type of name',type(name),'Name :',name)
print('type of age',type(age),'Age:',age)
print('type of student',type(is_student),'Is Student:',is_student)
print('type of weight',type(Weight),'Weight:',Weight)

print('\nAfter TypeCasting.....')
age=str(age)
print(age)
print('The datatype is:',type(age))
Weight=int(Weight)
print(Weight)
print('The datatype is:',type(Weight))