class han:
    def __init__(self, msg: str):
        self.msg = msg

    def ha(self) -> str:
        s = ''
        if self.msg == '1':
             s = '剪刀'
        elif self.msg == '2':
             s = '俗頭'
        elif self.msg == '3':
             s = '布'
        else:
             s = '4'
        return s                