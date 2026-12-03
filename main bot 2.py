import discord
from guess_hand import GU
from hand_an import hand_a
from hand import han
import random
import time
import asyncio
from isED import isE
from isCD import isC
from pathlib import Path
from discord.ext import commands
from respon import res
from action import act
from isOP import O
import atexit
import subprocess
import sys
import requests
from urllib.parse import urlparse
import webbrowser
from datetime import datetime
import os
from typing import Optional  
from ddgs import DDGS
from datetime import datetime
from openai import OpenAI
import webbrowser
import json
from functools import partial


ai_client = OpenAI(base_url="http://localhost:1234/v1", api_key="lm-studio")
ai_model = "lmstudio-community/qwen3.5-9b"

def is_valid_url(url: str) -> bool:
        
    try:
        result = urlparse(url)
        return bool(result.netloc)  # Returns True if there's a valid network location
    except Exception:
        return False

def open_safe_url(url: str) -> dict:
    # List of allowed domains (expand as needed)
    SAFE_DOMAINS = {
        "lmstudio.ai",
        "github.com",
        "google.com",
        "wikipedia.org",
        "weather.com",
        "stackoverflow.com",
        "python.org",
        "docs.python.org",
    }

    try:
        # Add http:// if no scheme is present
        if not url.startswith(('http://', 'https://')):
            url = 'http://' + url

        # Validate URL format
        if not is_valid_url(url):
            return {"status": "error", "message": f"Invalid URL format: {url}"}

        # Parse the URL and check domain
        parsed_url = urlparse(url)
        domain = parsed_url.netloc.lower()
        base_domain = ".".join(domain.split(".")[-2:])

        if base_domain in SAFE_DOMAINS:
            webbrowser.open(url)
            return {"status": "success", "message": f"Opened {url} in browser"}
        else:
            return {
                "status": "error",
                "message": f"Domain {domain} not in allowed list",
            }
    except Exception as e:
        print(f"❌開啟網站時噴錯: {str(e)}")
        return {"status": "error", "message": str(e)}

def analyze_directory(path: str = ".") -> dict:
    """Count and categorize files in a directory"""
    try:
        stats = {
            "total_files": 0,
            "total_dirs": 0,
            "file_types": {},
            "total_size_bytes": 0,
        }

        for entry in os.scandir(path):
            if entry.is_file():
                stats["total_files"] += 1
                ext = os.path.splitext(entry.name)[1].lower() or "no_extension"
                stats["file_types"][ext] = stats["file_types"].get(ext, 0) + 1
                stats["total_size_bytes"] += entry.stat().st_size
            elif entry.is_dir():
                stats["total_dirs"] += 1
                # Add size of directory contents
                for root, _, files in os.walk(entry.path):
                    for file in files:
                        try:
                            stats["total_size_bytes"] += os.path.getsize(os.path.join(root, file))
                        except (OSError, FileNotFoundError):
                            continue

        return {"status": "success", "stats": stats, "path": os.path.abspath(path)}
    except Exception as e:
        print(f"❌ 分析當前系統檔案時噴錯: {str(e)}")
        return {"status": "error", "message": str(e)}

# 1. 把同步搜尋邏輯搬到最外面，當作一個獨立的工具函式
def _perform_ddgs_sync(q: str):
    print(f"DEBUG: [Thread] 開始搜尋關鍵字: {q}")
    
    # 嘗試不同的地區設定，有助於繞過限制
    regions = ['wt-wt', 'us-en', 'tw-tzh'] 
    
    for attempt in range(len(regions)):
        try:
            # 隨機稍微等待一下，模擬真人行為
            time.sleep(random.uniform(1.0, 2.5))
            
            with DDGS() as ddgs:
                # 關鍵：加上 region 和明確的關鍵字處理
                results = ddgs.text(
                    query=q,
                    region=regions[attempt], # 每次換個地區試試
                    safesearch='moderate',
                    timelimit='y' # 限制在一年內，通常回傳較快且穩
                )
                
                final_list = []
                for i, r in enumerate(results):
                    if i >= 5: break
                    final_list.append(r)
                
                if final_list:
                    print(f"DEBUG: [Thread] 第 {attempt+1} 次嘗試成功！抓到 {len(final_list)} 筆")
                    return final_list
                else:
                    print(f"DEBUG: [Thread] 第 {attempt+1} 次嘗試結果為空，換個地區...")
                    
        except Exception as e:
            print(f"DEBUG: [Thread] 第 {attempt+1} 次嘗試噴錯: {e}")
            # 如果是連線問題，提早跳出或更換
            continue
          
    return []

# 非同步介面，負責管理 Async 流程
async def search_web(search_query: str) -> dict:
    print(f"🦊 正在幫泥翻找網路資料: {search_query}...")
    
    try:
        loop = asyncio.get_running_loop()
        
        # 使用剛剛抽離出來的外層函式
        # 不需要再定義內部的 sync_search 了
        search_func = partial(_perform_ddgs_sync, search_query)
        
        # 執行並等待結果
        raw_results = await asyncio.wait_for(
            loop.run_in_executor(None, search_func), 
            timeout=30.0 # 給搜尋多一點點時間
        )
        
        if not raw_results:
            return {"status": "error", "content": "搜尋結果空空如也"}

        print(f"DEBUG: 成功抓到 {len(raw_results)} 筆資料！")

        formatted_results = "\n\n".join([
            f"標題: {r['title']}\n摘要: {r['body']}\n連結: {r['href']}" 
            for r in raw_results
        ])
        
        return {"status": "success", "content": formatted_results}

    except asyncio.TimeoutError:
        print("❌ 搜尋超時！")
        return {"status": "error", "content": "網路塞車了，本🦊拿不到資料..."}
    except Exception as e:
        print(f"❌ 搜尋噴錯: {str(e)}")
        return {"status": "error", "content": str(e)}

tools = [
    {
        "type": "function",
        "function": {
            "name": "open_safe_url",
            "description": "Open a URL in the browser if it's deemed safe",
            "parameters": {
                "type": "object",
                "properties": {
                    "url": {
                        "type": "string",
                        "description": "The URL to open",
                    },
                },
                "required": ["url"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "analyze_directory",
            "description": "Analyze the contents of a directory, counting files and folders.",
            "parameters": {
                "type": "object",
                "properties": {
                    "path": {
                        "type": "string",
                        "description": "The directory path to analyze. Defaults to current directory if not specified.",
                    },
                },
                "required": [],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "search_web",
            "description": "Get anything the user want to know on the internet",
            "parameters": {
                "type": "object",
                "properties": {
                    "search_query": {
                        "type": "string",
                        "description": "The thing that user want to know on the internet",
                    },
                },
                "required": [],
            },
        },
    },
]


async def process_tool_calls(response, messages):
    """
    處理工具呼叫，並將結果回傳給 AI 進行第二次推理。
    """
    msg_obj = response.choices[0].message
    tool_calls = msg_obj.tool_calls

    # 1. 先把 AI 「想呼叫工具」的這個動作紀錄到對話歷史中 (必要的規定)
    messages.append(msg_obj)

    for tool_call in tool_calls:
        function_name = tool_call.function.name
        arguments = json.loads(tool_call.function.arguments)

        # ⭐ 初始化 result，避免報錯
        result = {"status": "error", "message": "Unknown function call"}
        
        if function_name == "open_safe_url":
            url = arguments.get("url", "")
            print(f"🦊 正在幫主人打開網站: {url}")
            result = open_safe_url(url)
        # ⭐ 補上這一段：讓小狐狸會用分析工具
        elif function_name == "analyze_directory":
            path = arguments.get("path", ".")
            print(f"🦊 正在幫主人分析路徑: {path}")
            result = analyze_directory(path) # 這是你原本寫好的同步 Function
        elif function_name == "search_web":
            query = arguments.get("search_query", "")
            # 這裡就是你剛才抓到的 5 筆資料！
            result = await search_web(query)
        else:
            print(f"⚠️ 小狐狸試圖呼叫不存在的工具: {function_name}")
            # 如果不存在，我們還是要回傳一個結果給 AI，告訴它這不行
            result = {"status": "error", "message": f"Tool {function_name} not found"}
         

        # ⭐ 關鍵：定義你要餵回給 AI 的字串內容
        # 我們把整個 result 字典轉成 JSON 字串
        #result_json_string = json.dumps(result, ensure_ascii=False)
        
        
        # 2. 將搜尋結果作為 "tool" 角色存入 messages
        messages.append({
            "role": "tool",
            "tool_call_id": tool_call.id, # 必須跟上面的 tool_call 一致
            "name": function_name,
            "content": json.dumps(result, ensure_ascii=False) # 這裡就是 AI 要讀的資料！
        })

    # 3. ⭐⭐⭐ 最重要的一步：帶著「搜尋結果」再次請求 AI
    # 這樣 AI 才會看到工具回傳的東西，並整理成最終答案
    print("🦊 正在將結果餵回給小狐狸進行總結...")
    second_response = ai_client.chat.completions.create(
        model=ai_model,
        messages=messages,
    )

    return second_response

async def chat(message: str, messages: list) -> str: 
    
    while True:

        # Add user message to conversation
        messages.append({"role": "user", "content": message})

        try:
            # Get initial response
            response = ai_client.chat.completions.create(
                model=ai_model,
                messages=messages,
                tools=tools,
            )

            # !!! 關鍵檢查點 1：確認有沒有抓到 tool_calls
            response_message = response.choices[0].message

            # 判斷是否需要處理工具調用
            #if response_message.choices[0].message.tool_calls:
            if response_message.tool_calls:
                print("🦊 偵測到工具呼叫需求！準備執行...")
                current_response = await process_tool_calls(response, messages) # ✅ 這才是現金（結果）
            else:
                current_response = response

            # 核心邏輯：從 response 中提取「真正有內容」的部分
            msg_obj = current_response.choices[0].message
        
            # 這裡要用 getattr 因為不是每個模型都有 reasoning_content 欄位
            content_to_send = getattr(msg_obj, 'content', "") or ""
            reasoning = getattr(msg_obj, 'reasoning_content', "") or ""

            # 如果 content 是空的，就拿 reasoning 當作內容
            display_content = content_to_send if content_to_send.strip() else reasoning

            # 3. 更新對話歷史：這很重要！
            # 如果不更新 content，模型下次會忘記自己說過什麼
            messages.append(
                {
                "role": "assistant",
                "content": display_content, 
                }
            )
            return display_content        
        except Exception as e:           
            return f"\nAn error occurred: {str(e)}"
            
def exit_program():
    sys.exit(0)

def change():
    project_dir = Path(__file__).resolve().parent
    target = project_dir / "music_main.py"

    subprocess.run(
        [sys.executable, str(target)],
        cwd=str(project_dir),
    )  

def WEL(g, c):
    re = GU(g, c)
    r = re.result()
    return r

def isCO(msg):
    de = 0
    if(msg == '1' or msg == '0'):
        de = 1
    return de

def hand_pr(msg):
    h = ''
    if isinstance(msg, int):
        hand = hand_a(msg)
        h = hand.convert()
    else:    
        hand = han(msg)
        h = hand.ha()
    return h

def isG(msg):
    g = 0
    if(msg[0] == '!'):
        if(msg[1:] == 'guess'):
            g = 1
    elif(msg[0] == '>'):
        if(msg[1:] == 'exit'):
            g = 2 
        elif(msg[1:] == 'change'):
            g = 3
        elif(msg[1:] == 'ask'):
            g = 4               
    return g

def isO(msg):
    filt = O(msg)
    f = filt.Operator()
    return f

def inspire(msg):
    resp = res(msg)
    r = resp.re()
    acti = act(r)
    a = acti.ac()
    return a

def isD(msg):       
        d = 0
        detectorE = isE(msg)              
        e = detectorE.detect()
        detectorC = isC(msg)
        c= detectorC.detect()
        '''if(e == 1 or c == 1):
            d = 1  '''
        if(e != 0):
            d = e
        elif(c != 0):
            d = c     
        return d

class MyClient(discord.Client):  

    async def on_ready(self):
        print(f'Logged on as {self.user}!')

    async def on_message(self, message):        
        print(f'Message from {message.author}: {message.content}')
        
        # don't respond to ourselves
        if message.author == client.user:
          return
        # 如果訊息沒有內容，直接不理它
        if not message.content:
          return

        #If user type command "$hello"
        #if message.content.startwith('$hello'):
        if message.content.startswith(message.content):            
            d = isO(message.content) 
            if (d != 0):
                a = inspire(message.content)
                # Respond to user
                # if d == 1 send message to channel or d == 2 send message to the user
                if d == 1:
                    await message.channel.send(a)  
                else: 
                    await message.author.send(a)    

        if(isG(message.content) == 1):
            await message.channel.send('好欸!跟本🦊玩遊戲')
            c = 1
            while(c != 0 or e != 0):
                e = 0
                await message.channel.send('我們來猜拳吧!!! 請輸入數字 1:剪刀 2:俗頭 3:布')

                def is_correct(m):
                    return m.author == message.author and m.content.isdigit()

                answer = random.randint(1, 3)
                an = hand_pr(answer)
                
                try:
                    guess = await self.wait_for('message', check=is_correct, timeout=5.0)
                    hand = hand_pr(guess.content) 
                except asyncio.TimeoutError:
                        return await message.channel.send(f'抱歉, 泥花太多時間了我出了{an}.')                
                
                r = WEL(int(guess.content), answer)
                match r:
                    case 1:
                        await message.channel.send(f'泥贏了!!!我出了{an} 你出了{hand} 泥好厲害<:fox_WL:1302136516746940426>')
                    case 2: 
                        await message.channel.send(f'Oops.看起來是平手了 我們雙方都出了{an}')
                    case 0:
                        await message.channel.send(f'本🦊贏了!!!我出了{an} 你出了{hand} <:fox_grade:1302136750746894450>')
                    case 3:
                        e = 1
                        await message.channel.send('請輸入 1:剪刀 2:俗頭 3:布😡😡😡')
                        continue
                
                await message.channel.send('還要繼續跟本🦊玩嗎?(0/1) 0:不要 1:要')
                dec = await self.wait_for('message', check=is_correct)
                co = isCO(dec.content)
                while(co != 1):
                    await message.channel.send('請輸入 1 or 0!😡 本🦊要生氣氣了!(0/1)')
                    dec = await self.wait_for('message', check=is_correct)
                    co = isCO(dec.content)
                c = int(dec.content)    
    
        #Detect if user said any dirty_word from message
        if(isD(message.content) != 0):
            count = isD(message.content)
            if(count == 1):
                await message.channel.send('不要髒髒😡<:fox_angry:1301895892693028964><:fox_mad:1301898271207329884>')
            else:
                await message.channel.send(f'不要髒髒😡<:fox_angry:1301895892693028964><:fox_mad:1301898271207329884>!!!還罵了{count}次😡😡😡')

        if(isG(message.content) == 2):
            await message.channel.send('本🦊要離開下線了!!!掰掰<:fox_background:1311587162126422037><:fox_leave:1311587366275911770>')
            exit_program()  
        
        if(isG(message.content) == 3):
            await message.channel.send('好ㄟ!!!現在是音樂時間!!!<:u1f98a_u1f60e:1312812962037235842>🎶 交給你了🦊👾!!!')
            atexit.register(change)
            exit()
        
        if(isG(message.content) == 4):
            await message.channel.send('hery!chat with me🦊!!! 好欸!跟本🦊聊天互動!!! 使用"quit"停止與本🦊互動')

            timezone = datetime.now().astimezone().tzinfo
            current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S") 
            messages = [
                {
                    "role": "system",
                    "content": f"The current time is {current_time}({timezone}) and these capabilities you can use: open safe web links, search some informations that user ask for searching on the internet, and analyze directory contents.Use these capabilities whenever they might be helpful.And, you're a little white fox girl.🦊Always answer in cute and childish as a little white fox🦊 girl.When you have any emotion use these emojis: grade: <:fox_grade:1302136750746894450>  joyful: <:fox_joyful:1302149910803779614>  mad: <:fox_mad:1301898271207329884>  confuse: <:fox_confuse:1302137111272755293> ",
                }
            ]
            
            while True: 
                def is_correct(m): 
                    return (
                                m.author == message.author
                                and m.channel == message.channel
                    ) 
                user_input = await self.wait_for('message', check=is_correct) 
                if user_input.content.lower() == 'quit': 
                    await message.channel.send('好吧!祝泥今天愉快!!!期待下次再與我多互動!!!<:fox_love:1302149910803779614>') 
                    break                       
                
                bot_response = await chat(user_input.content, messages)                
                await self.send_large_message(message.channel, bot_response)

                                                    
    async def on_member_join(self, member):
        guild = member.guild
        if guild.system_channel is not None:
            to_send = f'歡迎 {member.mention} 來到 {guild.name}!我是⛩️🦊 頻道的嚮導!在這裡能讓你的點子盡情的隨你揮霍與發揮.In here, make your dream come true!!!'    
            await guild.system_channel.send(to_send)

    @staticmethod
    async def send_large_message(channel, content):
        while len(content) > 2000:
                await channel.send(content[:2000])
                content = content[2000:]

        await channel.send(content)
 
intents = discord.Intents.default()
intents.message_content = True
intents.members = True  
client = MyClient(intents=intents)
client.run('DISCORD_BOT_KEY')
