import requests
from bs4 import BeautifulSoup
import openai
import time
import os
import httpx
from dotenv import load_dotenv

load_dotenv()

# ВСЕ ПЕРЕМЕННЫЕ ИЗ ДОТЕНВА
API_KEY = os.getenv("API_KEY")
AI_MODEL = os.getenv("AI_MODEL")
BASE_URL = os.getenv("BASE_URL")

# ДВА СПИСКА INFO - ДЛЯ СПАРШЕННОЙ ИНФОРМАЦИИ, CONTEXT - ДЛЯ КОНТЕКСТА СООБЩЕНИЙ
info = []
context = []

http_client = httpx.Client(trust_env=False, proxy=None)
client_openai = openai.OpenAI(
    api_key=API_KEY,
    base_url=BASE_URL,
    http_client=http_client,
)

# ПАРСИМ НОВОСТИ ИЗ САЙТА ЛИЦЕЯ
url = "https://licey-internat64.gosuslugi.ru/roditelyam-i-uchenikam/novosti/"
html = requests.get(url).text
soup = BeautifulSoup(html, "html.parser")
for tag in soup(["script", "style"]):
  tag.decompose()
# ОБРЕЗАЮ ИСКЛЮЧИТЕЛЬНО НОВОСТИ
text = (soup.get_text(separator="\n", strip=True))[3200:5000]
info.append(text)


url = "https://licey-internat64.gosuslugi.ru/glavnoe/kontakty/"
html = requests.get(url).text
soup = BeautifulSoup(html, "html.parser")
for tag in soup(["script", "style"]):
  tag.decompose()
text = (soup.get_text(separator="\n", strip=True))
info.append(text)



# ГОТОВИМСЯ К ОТВЕТУ
while True:
    question = input("\n\nЧто вас интересует?>> ")
    if question.lower() in ("выход", "quit", "выйти", "стоп"):
        break
    context.append(question) # ДОБАВЛЯЕМ СООБЩЕНИЕ ПОЛЬЗОВАТЕЛЯ В СПИСОК С КОНТЕКСТОМ
    response = client_openai.chat.completions.create(
        model=AI_MODEL,
        messages=[
            {"role": "system", "content": 'Ты полезный ИИ ассистент ГАПОУ СО"Саратовский областной образовательный комплекс-Политехнический колледж-Лицей-интернат 64". Твоя задача помогать пользователю со всеми его вопросами и консультировать его по лицею. Всю информацию ты получаешь в запросе пользователя'},
            {"role": "user", "content": "вопрос пользователя: " + question + "Контекст(что пользователь писал ранее): " + str(context) + " system information(не отностится к вопросу пользователя): Информация по лицею: " +  str(info)},
        ],
    )
    ai_otvet = response.choices[0].message.content

    print(ai_otvet)