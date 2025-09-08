class Logger:
    _instance = None

    def __new__(cls, *args, **kwargs):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

# Example
l1 = Logger()
l2 = Logger()
print(l1 is l2)  # True
