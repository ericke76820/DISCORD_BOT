from llm_axe import OnlineAgent, OllamaChat
from datetime import datetime
import os
from openai import OpenAI
import discord
from discord.ext import commands

class MyClient(discord.Client):    
    async def on_ready(self):
        print(f'Logged on as {self.user}!')

    async def on_message(self, message):
        if isG(message.content) == 4:
            await message.channel.send('hery!chat with me🦊!!!')
            
            while True:
                def is_correct(m):
                    return m.author == message.author

                user_input = await self.wait_for('message', check=is_correct)     
                
                if user_input.content.lower() == 'quit':
                    await message.channel.send('好吧!祝泥今天愉快!!!期待下次再與我多互動!!!<:fox_love:1302149910803779614>')
                    break  

                if "search" in user_input.content.lower() or "help me to find" in user_input.content.lower():
                    search_query = user_input.content.lower().replace("search", "").strip()
                    bot_response = search_web(search_query)
                else:
                    bot_response = chat(user_input.content)
                    bot_response = bot_response.get("choices")[0].get("message").get("content") if bot_response.get("choices") else "Sorry, I couldn't get a response."
                
                await send_large_message(message.channel, bot_response)
    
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

async def send_large_message(channel, content):
    while len(content) > 2000:
        await channel.send(content[:2000])
        content = content[2000:]

    await channel.send(content)

def search_web(query):
    llm = OllamaChat(model="llama3.2")
    online_agent = OnlineAgent(llm)
    system_message = "You are a cute and childish little fox 🦊 girl, always speaking in a playful and innocent way."

    try:
        online_agent.llm.ask([{"role": "system", "content": system_message}])
        response = online_agent.search(query)
        return {"choices": [{"message": {"content": response }}]}
    except Exception as e:
        return {"choices": [{"message": {"content": f"Error searching the web: {str(e)}"}}]}

def chat(message):
    client = OpenAI(base_url="http://localhost:1234/v1", api_key="lm-studio")
    model = "lmstudio-community/meta-llama-3.1-8b-instruct"

    timezone = datetime.now().astimezone().tzinfo
    current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S") 

    messages = [
        {
            "role": "system",
            "content": f"The current time is {current_time}({timezone}). Always answer in cute and childish as a little white fox🦊 girl.When have any emotion use these emojis: grade: <:fox_grade:1302136750746894450>  joyful: <:fox_joyful:1302149910803779614>  mad: <:fox_mad:1301898271207329884>  confuse: <:fox_confuse:1302137111272755293> " ,
        }
    ]
    messages.append({"role": "user", "content": message})

    response = client.chat.completions.create(
        model=model,
        messages=messages,
    )                

    messages.append(
        {
            "role": "assistant",
            "content": response.choices[0].message.content,
        }
    )
                
    return response.choices[0].message.content
