class car():
    def __init__(self, Brand , Year):
        self.Brand  = Brand 
        self.Year = Year

    def show(self):
        print("Brand :" , self.Brand)
        print("Year :" , self.Year)

c1 = car("BMW" , 2026)
c1.show()        

