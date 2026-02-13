Python 3.14.0 (tags/v3.14.0:ebf955d, Oct  7 2025, 10:15:03) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#ASCII
#CHR()
chr(80)
'P'
chr(65)
'A'
chr(90)
'Z'
char("a")
Traceback (most recent call last):
  File "<pyshell#5>", line 1, in <module>
    char("a")
NameError: name 'char' is not defined. Did you mean: 'chr'?
>>> 
>>> chr(30)
'\x1e'
>>> chr(19)
'\x13'
>>> 
>>> #ORDER
>>> ord("a")
97
>>> ord("z")
122
>>> ord("v")
118
>>> ord(97)
Traceback (most recent call last):
  File "<pyshell#14>", line 1, in <module>
    ord(97)
TypeError: ord() expected string of length 1, but int found
>>> 
>>> 
>>> #task
>>> for i in range(65,91):
...     print(chr(i),end=" ")
... 
...     
A B C D E F G H I J K L M N O P Q R S T U V W X Y Z 
>>> 
>>> for i in range(a,z):
...     print(chr(i),end=" ")
... 
...     
Traceback (most recent call last):
  File "<pyshell#22>", line 1, in <module>
    for i in range(a,z):
NameError: name 'a' is not defined
>>> for i in range(97,123):
...     print(chr(i),end=" ")
... 
a b c d e f g h i j k l m n o p q r s t u v w x y z 
