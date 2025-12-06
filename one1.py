mylist = [1,2,3]
len(mylist)

print(len(mylist))

class Book():
    def __init__(self, title, author, pages):
        self.title = title
        self.author = author
        self.pages = pages
    
    def __str__(self):
        return f"Title: {self.title}, Author: {self.author}"

    def __len__(self):
        return self.pages

    def __del__(self):
        print("Your object is dead")

b = Book("Python rocks","me", 200)
print(b)
print(len(b))

del b

try:
    print(b)
except:
    print("B not found")

from moodule import mymodule
from moodule.subpackage import sub

sub.my_func()
mymodule.my_func()
