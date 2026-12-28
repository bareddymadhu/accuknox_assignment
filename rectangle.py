class Rectangle:

    def __init__(self, length: int, width: int):
        self.length = length
        self.width = width

    def __iter__(self):

        yield {"length": self.length}

        yield {"width": self.width}


# Create object
r = Rectangle(10, 5)

# Iterate over object
for item in r:
    print(item)