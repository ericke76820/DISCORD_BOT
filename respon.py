
class res:
    def __init__(self, message: str) :
        self.message = message
    def re(self) -> None:
        r = ''
        if self.message[1:] == 'hello':
            r = '1'
        elif self.message[1:] == 'introduce':
            r = '2'
        elif self.message[1:] == 'help':
            r = '3'
        elif self.message[1:] == 'roll a dice':
            r = '4'
        else:
            r = '5'
        return r             
