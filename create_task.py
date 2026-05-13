import asyncio
from main import Bot
from osnova.marusya import get_wiki_fact_by_date
from datetime import datetime, date, time
async def create_task_function(bot):
    while True:
        now = datetime.now()
        hour = now.hour
        minute = now.minute

        # if hour == 13 and minute == 13:
        #     text = get_wiki_fact_by_date(data)

            # bot.send_message()
#запись индефикаторов пользоватклей
#with open("user_ids.txt", mode = "w+")as f :
    #f.write(message.from_user.id+ "\n")r3r
