class Book:
    def __init__(self, name, author):
        self.name = name
        self.author = author

    def __str__(self):
        return f"{self.name} by {self.author}"

# Misol:
kitob = Book("Don Kishot", "Miguel de Cervantes")
print(kitob)  # Don Kishot by Miguel de Cervantes
```

```python
class Book:
    def __init__(self, name, author):
        self.name = name
        self.author = author

    def get_info(self):
        return f"{self.name} by {self.author}"

# Misol:
kitob = Book("Don Kishot", "Miguel de Cervantes")
print(kitob.get_info())  # Don Kishot by Miguel de Cervantes
