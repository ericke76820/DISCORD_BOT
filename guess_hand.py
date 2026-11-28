class GU:
    def __init__(self, g: int , c: int):
        self.g = g
        self.c = c   
    def result(self) -> int:

        default = 3

        return getattr(self, 'case_' + str(self.g), lambda: default)()
    
    def case_1(self):
        if(self.c == 3):
            d = 1
        elif(self.c == self.g):
            d = 2
        else:
            d = 0
        return d

    def case_2(self):
        if(self.c == 3):
            d = 0
        elif(self.c == self.g):
            d = 2
        else:
            d = 1
        return d
    
    def case_3(self):
        if(self.c == 1):
            d = 0
        elif(self.c == self.g):
            d = 2
        else:
            d = 1
        return d
