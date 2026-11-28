class isE:
        def __init__(self, msg: str):
                self.msg = msg
        def detect(self) -> None:
            dirty_E = ['FUCK', 'FUCKING', 'NMSL']
            word = ''
            e = 0

            for char in self.msg:
                if char.isalpha():
                        word += char.upper()
                        if word in dirty_E:
                                e += 1
                                word = ''
                else:
                        word = ''              

            return e 