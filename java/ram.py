class laptop:
    def __init__(self):
        self.price=0
        self.ram=""
        self.processor=""
    def display(self):
        print("displays")
hp=laptop()
hp.price=5000
hp.ram="pap"
print(hp.ram)
