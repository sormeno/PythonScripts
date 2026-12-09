from lib.mail import *
from lib.mail_config import MAIL_TO
from lib.mail_config import TODOIST_BEARER
from lib.pge_events import check_pge_events
from datetime import datetime
import requests
from bs4 import BeautifulSoup
import time

MAIL_SUBJECT = 'Dzień dobry!'

now = datetime.now()
today_meteo = now.strftime("%Y%m%d")
today_todoist = now.strftime("%Y-%m-%d")

def get_meteo():
    return f'<h3>Pogoda na dziś</h3><img src="https://app.ometeo.pl/meteogram/52.2374,21.0713.png?name=Praga-Po%C5%82udnie&legend=0">'

def get_today_inbox(url, headers, inbox_id):
    data = requests.get(url+'tasks',headers=headers)
    tasks = data.json()

    today_inbox=[]
    for task in tasks:
        if task["due"]!=None and task["due"]["date"]==today_todoist and task["project_id"]==inbox_id:
            today_inbox.append(task["due"]["string"]+"   "+task["content"])
    
    today_inbox.sort()
    result = '<h3>Dzisiejsze taski</h3>'
    for task in today_inbox:
        result = result + task + '<br>'
    return result


url = 'https://api.todoist.com/api/v1/'
headers = {"Authorization": TODOIST_BEARER }


# try:
#     todoist=get_today_inbox(url,headers,'2155964695')
# except Exception as e: 
#     todoist = f"<h5>Todoist Error</h5>{e}"
try:
    pge_narodowy = check_pge_events()
except Exception as e:
    pge_narodowy = f"<h5>PGE Narodowy Check Error</h5>{e}"
try:
    meteo = get_meteo()
except Exception as e: 
    meteo = f"<h5>Meteo Error</h5>{e}"

header = f'<h2>Dzień dobry! Dzisiaj jest {now.strftime("%A, %d %B %Y")}</h2>'

msg_html = f'<html><head>{header}</head>{pge_narodowy}<br>{meteo}<body></body></html>'
smtp_client = SMTP()
smtp_client.send_email(MAIL_TO, MAIL_SUBJECT, msg_html_content=msg_html)
smtp_client.close()
