import requests
import time
from plyer import notification
url="https://official-joke-api.appspot.com/random_joke"






for joke in range(1,5):
    response=requests.get(url)
    data=response.json()
    setup=data["setup"]
    punch=data["punchline"]
    #print(setup,"\n",punch)
    #print("*********************")
    notification.notify(title="New Joke!!",
                        message=f"{setup},\n,{punch}",
                        timeout=10)

