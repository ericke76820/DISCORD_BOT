from random import randint
class act:
    def __init__(self, message: str):
        self.message = message
    def ac(self) -> None:
        d = randint(1, 6)
        s = ''
        if self.message == '1':
            s = '泥好!!!❤️'
        elif self.message == '2':
            s = '你好!!! 我是阿柏的好助手<:fox_robot:1302137504727826453> 是阿柏用絞盡腦汁的腦力和他的時間所開發ㄉ頻道小助手 目前還在開發階段也是頻道的髒話警察 小心!!!不要給窩說出髒話來<:fox_quiet:1302136669981376582><:fox_watching:1302149031996297247> 我會嚴厲斥責你!!!<:fox_fire:1302148969689776218>'
        elif self.message == '3':
            s = '目前本🦊有的功能還很少!!!<:fox_Awkward:1302150808342892605> 你可以用以下指令與我🦊互動 使用"$"為開頭將"公開"向大家互動 使用"?"為開頭將"悄悄"回復<:fox_demo:1302136433171107850> ">"為開頭 "hello":會跟你問好!<:fox_love:1302149910803779614> "introduce":我會自我介紹!!!<:fox_grade:1302136750746894450> "roll a dice":會擲出骰子🎲🎲 特殊功能 - "!guess":跟本🦊玩猜拳 ">"作為開頭 "ask":與我聊天互動<:fox_love:1302149910803779614> "exit":我會下線離開<:fox_leave:1311587366275911770> "change":音樂時間<:fox_chill:1312812962037235842><:fox_chill:1312812962037235842>' 
        elif self.message == '4':
            s = d
        else:
            s = '<:fox_terrible:1302150762641752144>'
        return s     
        