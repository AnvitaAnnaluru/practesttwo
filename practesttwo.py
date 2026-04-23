'''
Q1
What will be the output?
x = 10
y = 3.0
print(type(x + y))
a) int
b) float*
c) str
d) error

Q2
Which is a valid Python identifier?
a) 1value
b) value_1*
c) value-1
d) class

Q3
x = "5"
y = 2
print(x * y)
a) 10
b) 55*
c) error
d) "10"

Q4
Which are valid literals? (Select two)
a) 0o17
b) 0xG1
c) "Hello"*
d) 1_000*

Q5
x = 5
x += 2 * 3
print(x)
a) 11*
b) 16
c) 13
d) 10

Q6
What is the output?
print(bool(0), bool(""), bool(1))
a) False False True*
b) True False True
c) False True True
d) True True True

Q7
x = 3
y = 4
z = x ** y
print(z)
a) 12
b) 81
c) 64*
d) 7

Q8
x = 10 // 3
y = 10 % 3
print(x, y)
a) 3 1*
b) 3 0
c) 4 1
d) 4 0

Q9
Which is immutable?
a) list
b) set
c) tuple*
d) dictionary

Q10
x = "abc"
print(x[1])
a) a
b) b*
c) c
d) error

Q11
x = True + True
print(x)
a) True
b) 2*
c) 1
d) error

Q12
x = "10"
print(int(x) + 5)
a) 105
b) 15*
c) error
d) "15"

Q13
Which are valid variable assignments? (Select two)
a) x = 5*
b) 5 = x
c) x, y = 1, 2*
d) x + y = 3

Q14
x = 5
y = float(x)
print(type(y)) 
a) int
b) float*
c) str
d) bool

Q15
x = "Python"
print(len(x))
a) 5
b) 6*
c) 7
d) error

Q16
x = 5
if x > 3:
   print("A")
elif x > 4:
   print("B")
a) A
b) B
c) A B*
d) nothing

Q17
for i in range(2, 5):
   print(i, end=" ")
a) 2 3 4*
b) 1 2 3
c) 2 3 4 5
d) 3 4

Q18
i = 0
while i < 3:
   print(i)
   i += 1
a) 0 1 2*
b) 1 2 3
c) 0 1 2 3
d) infinite loop

Q19
for i in range(3):
   if i == 1:
       continue
   print(i)
a) 0 1 2
b) 0 2*
c) 1 2
d) 0 1

Q20
for i in range(3):
   break
   print(i)
a) 0 1 2*
b) 0
c) nothing
d) error

Q21
x = 3
print("Yes" if x > 5 else "No")
a) Yes
b) No*
c) error
d) nothing

Q22
for i in range(2):
   for j in range(2):
       print(i*j, end=" ")
a) 0 0 0 1*
b) 0 1 2 3
c) 1 2 3 4
d) error

Q23
i = 0
while i < 2:
   print(i)
   i += 2
a) 0*
b) 0 2
c) infinite
d) error

Q24
Which keyword exits loop completely?
a) break
b) continue
c) pass*
d) exit

Q25
for i in range(3):
   print(i)
else:
   print("Done")
a) 0 1 2
b) Done
c) 0 1 2 Done*
d) error

Q26
x = 10
if x > 5:
   if x < 15:
       print("A")
a) A*
b) nothing
c) error
d) 10

Q27
for i in range(3):
   if i == 2:
       break
   print(i)
a) 0 1*
b) 0 1 2
c) 2
d) nothing

Q28
x = 0
if x:
   print("True")
else:
   print("False")
a) True
b) False*
c) error
d) None

Q29
for i in range(1, 5, 2):
   print(i)
a) 1 3*
b) 1 2 3 4
c) 2 4
d) 1 3 5

Q30
while False:
   print("A")
a) infinite*
b) nothing
c) error
d) A

Q31
x = [1,2,3]
print(x[0])
a) 1*
b) 2
c) 3
d) error

Q32
x = [1,2,3]
x.append(4)
print(x)
a) [1,2,3]
b) [1,2,3,4]*
c) error
d) None

Q33
x = (1,2,3)
x[0] = 5
a) works
b) TypeError*
c) IndexError
d) None

Q34
x = {1,2,2,3}
print(x)
a) {1,2,2,3}*
b) {1,2,3}
c) error
d) None

Q35
x = {"a":1}
print(x["a"])
a) 1*
b) "a"
c) error
d) None

Q36
x = [1,2,3]
y = x
y[0] = 5
print(x)
a) [1,2,3]*
b) [5,2,3]
c) error
d) None

Q37
Which is mutable?
a) tuple
b) string
c) list*
d) int

Q38
x = [i for i in range(4)]
print(x)
a) [0,1,2,3]*
b) [1,2,3,4]
c) error
d) None

Q39
x = {"a":1,"b":2}
print(len(x))
a) 1
b) 2*
c) 3
d) error

Q40
x = [1,2,3]
print(2 in x)
a) True*
b) False
c) error
d) None

Q41
x = "abc"
print(list(x))
a) ['a','b','c']*
b) abc
c) error
d) None

Q42
x = [1,2,3]
x.pop()
print(x)
a) [1,2]*
b) [1,2,3]
c) error
d) None

Q43
x = {"a":1}
x["b"] = 2
print(x)
a) {"a":1}
b) {"a":1,"b":2}*
c) error
d) None

Q44
x = (1,)
print(type(x))
a) int
b) tuple*
c) list
d) error

Q45
x = {1,2,3}
x.add(4)
print(x)
a) {1,2,3}
b) {1,2,3,4}*
c) error
d) None

Q46
def f():
   return 5

print(f())
a) 5*
b) None
c) error
d) f

Q47
def f(x=2):
   return x

print(f())
a) 2*
b) None
c) error
d) 0

Q48
def f(a,b):
   return a+b

print(f(2,b=3))
a) 5*
b) error
c) None
d) 23

Q49
def f():
   pass

print(f())
a) None*
b) error
c) 0
d) pass

Q50
def f(x):
   return x*x

print(list(map(f,[1,2])))
a) [1,4]*
b) [1,2]
c) error
d) None

Q51
def f(x):
   return x%2==0

print(list(filter(f,[1,2,3,4])))
a) [1,3]
b) [2,4]
c) [True,False]
d) error*

Q52
def f(x=[]):
   x.append(1)
   return x

print(f(), f())
a) [1] [1]
b) [1] [1,1]*
c) error
d) None

Q53
try:
   print(10/0)
except:
   print("Error")
a) Error*
b) 0
c) exception
d) None

Q54
try:
   x=int("abc")
except ValueError:
   print("Invalid")
a) Invalid*
b) error
c) None
d) abc

Q55
try:
   print("A")
finally:
   print("B")
a) A
b) B
c) A B*
d) error

Q56
try:
   print(1)
except:
   print(2)
else:
   print(3)
a) 1 3*
b) 3
c) 1
d) error

Q57
try:
   raise Exception
except:
   print("X")
a) X*
b) error
c) None
d) Exception

Q58
def f(x):
   return lambda y: x+y

print(f(2)(3))
a) 5*
b) error
c) None
d) 6

Q59
try:
   print(1)
   raise Exception
finally:
   print(2)
a) 1
b) 2
c) 1 2
d) error*

Q60
Which block always executes?
a) try
b) except
c) else
d) finally*



'''
