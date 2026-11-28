class O:
    def __init__(self, message: str):
        self.message = message
    def Operator(self) -> None:
        a = 0
        s = self.message
        if(s[0] == '$'):
            a = 1
        elif(s[0] == '?'):
            a = 2
        else:
            a = 0
  
        return a