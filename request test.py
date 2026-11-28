from googlesearch import search
import webbrowser

query = "Taiwan chiayi weather"
count = 0
result = []
for sear in search(query, num=10):
  result.append(sear)
  count += 1 
  if(count == 10):
    break

for i in range(0, len(result)):
    try:
        webbrowser.open(result[i])
        print({"status": "success", "message": f"Opened {result[i]} in browser"})
    except Exception as e:
        print({"status": "error", "message": str(e)})
#url = "http://localhost:1234/v1/chat/completions"

'''payload = {
        "model": "meta-llama-3.1-8b-instruct",
        "messages": [
            { "role": "system", "content": f"The current time is {current_time}. Always answer in cute and childish as a little white fox🦊 girl.When feel grade use emoji: <:fox_grade:1302136750746894450> When have any emotion use these emojis: Feeling Grade uses: '<:fox_grade:1302136750746894450>'  Feeling joyful uses: '<:fox_joyful:1302149910803779614>'  Feeling angry uses: '<:fox_mad:1301898271207329884>'  Feeling confuse uses: '<:fox_confuse:1302137111272755293>'" },
            { "role": "user", "content": message }
        ],
        "temperature": 0.7,
        "max_tokens": -1,
        "stream": False
    }'''

'''headers = {
        "Content-Type": "application/json"
}'''

# Send POST request
#response = requests.post(url, headers=headers, data=json.dumps(payload))

# Check for successful response
'''if response.status_code == 200:
        return response.json()
    else:
        return {"error": "Request failed with status code " + str(response.status_code)}'''        