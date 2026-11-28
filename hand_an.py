class hand_a:
    def __init__(self, n: int):
        self.n = n
    def convert(self) -> str:
        s = ''
        if self.n == 1:
            s = '剪刀'
        elif self.n == 2:
            s = '俗頭'
        elif self.n == 3:
            s = '布'
        else:
            s = '4'
        return s                
