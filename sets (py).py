Python 3.13.0 (tags/v3.13.0:60403a5, Oct  7 2024, 09:38:07) [MSC v.1941 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license()" for more information.
>>> #python collection / non-primitive datatypes
>>> #-------------------------------------------
>>> #list / tuple / set / dictionary
>>> 
>>> #SET
>>> #---
>>> #set is enclosed with {} - curly braces
>>> #set is an unordered collection of data items
>>> #set values are unindexd
>>> #set never supports dulicate values
>>> #set values are popped from beginning to end (fifo)
>>> #set supports heterogenous values
>>> 
>>> bike = {'bmw 1000rr','kawasaki h2r','rc 390','ducati'}
>>> bike
{'kawasaki h2r', 'bmw 1000rr', 'rc 390', 'ducati'}
>>> type(bike)
<class 'set'>
>>> bike.add('himalayan 450')
>>> bike
{'rc 390', 'bmw 1000rr', 'kawasaki h2r', 'himalayan 450', 'ducati'}
>>> bike.pop()
'rc 390'
>>> bike
{'bmw 1000rr', 'kawasaki h2r', 'himalayan 450', 'ducati'}
>>> bike.remove('ducati')
bike
{'bmw 1000rr', 'kawasaki h2r', 'himalayan 450'}
bike.update(['rc 390','ducati'])
bike
{'rc 390', 'bmw 1000rr', 'kawasaki h2r', 'himalayan 450', 'ducati'}

#set operations
#--------------
squares = {1,4,9,16,25,36,49,64,81,100}
cubes = {1,8,27,64,125,216,343,512,729,1000}

squares
{64, 1, 4, 36, 100, 9, 16, 49, 81, 25}
cubes
{512, 1, 64, 8, 1000, 343, 216, 729, 27, 125}
squares.difference(cubes)
{100, 4, 36, 9, 16, 49, 81, 25}
cubes.difference(squares)
{512, 8, 1000, 343, 216, 729, 27, 125}
squares.intersection(cubes)
{64, 1}
cubes.intersection(squares)
{64, 1}
squares
{64, 1, 4, 36, 100, 9, 16, 49, 81, 25}
cubes
{512, 1, 64, 8, 1000, 343, 216, 729, 27, 125}
#creates an empty set
sat1
Traceback (most recent call last):
  File "<pyshell#39>", line 1, in <module>
    sat1
NameError: name 'sat1' is not defined
set1
Traceback (most recent call last):
  File "<pyshell#40>", line 1, in <module>
    set1
NameError: name 'set1' is not defined. Did you mean: 'set'?
type(set1)
Traceback (most recent call last):
  File "<pyshell#41>", line 1, in <module>
    type(set1)
NameError: name 'set1' is not defined. Did you mean: 'set'?
