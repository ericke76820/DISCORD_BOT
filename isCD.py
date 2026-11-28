class isC:
     def __init__(self, secetence: str):
          self.secetence = secetence
     
     def detect(self) -> None:
          keyW = ['他', '伐', '發', '機', '媽', '懶', '口', '性']
          dirty_C = ['幹', '靠', '機巴', '他媽的', '伐柯', '發克', '媽的', '懶蛋', '懶覺', '口爆', '性交']
          c = 0
          e = 0
          Cword = ''
          for char in self.secetence:
                    if char.isalpha():
                        if Cword in dirty_C:
                                e += 1 
                                c = 0
                                Cword = ''
                        else:
                            if char in keyW:
                                c = 1
                                Cword = '' 
                            if char in dirty_C:
                                  e += 1
                                  c = 0
                                  Cword = ''

                            if(c == 1):
                                Cword += char 
                                

          if Cword in dirty_C:
                e += 1
                Cword = ''
          return e 
     
'''
class isC:
     def __init__(self, secetence):
          self.secetence = secetence
     def detect(delf, secetence):
          keyW = ['他', '伐', '發', '機']
          dirty_C = ['幹', '靠', '機巴', '他媽的', '伐柯', '發克']
          c = 0
          e = 0
          Cword = ''
          for char in secetence:
                if char in dirty_C:
                    e = 1 
                    c = 0
                    Cword = ''
                else:
                    if char in keyW:
                        c = 1   
                    if(c == 1):
                        Cword += char 

          if Cword in dirty_C:
                e = 1
                Cword = ''
          return e
'''     



              
     