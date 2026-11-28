import requests
from bs4 import BeautifulSoup
import openai
import time
import os
import httpx
from dotenv import load_dotenv
from pywebio import start_server, config
from pywebio.input import input, FLOAT
from pywebio.output import put_text, put_button, clear, put_markdown, put_html, put_image
from pywebio.session import hold
from parser import parser

load_dotenv()

# ВСЕ ПЕРЕМЕННЫЕ ИЗ ДОТЕНВА
API_KEY = os.getenv("API_KEY")
AI_MODEL = os.getenv("AI_MODEL")
BASE_URL = os.getenv("BASE_URL")

# ДВА СПИСКА INFO - ДЛЯ СПАРШЕННОЙ ИНФОРМАЦИИ, CONTEXT - ДЛЯ КОНТЕКСТА СООБЩЕНИЙ
context = []
info = parser()

http_client = httpx.Client(trust_env=False, proxy=None)
client_openai = openai.OpenAI(
    api_key=API_KEY,
    base_url=BASE_URL,
    http_client=http_client,
)

def on_click():
    context.clear()
    put_markdown("✅ История диалога очищена")
    print("✅ История диалога очищена")
    
@config(title="Чат-бот лицея 64", theme="dark")
# ГОТОВИМСЯ К ОТВЕТУ
def que():
    put_button(
        "очистить историю диалога",
        onclick=on_click,
        color="primary",
        outline=False,
            )
    
    while True:
        question = input("\n\nЧто вас интересует?")
        put_markdown(f"\n\n\n👤Пользователь: {question}")
        if question.lower() in ("выход", "quit", "выйти", "стоп"):
            break
        context.append(question) # ДОБАВЛЯЕМ СООБЩЕНИЕ ПОЛЬЗОВАТЕЛЯ В СПИСОК С КОНТЕКСТОМ
        response = client_openai.chat.completions.create(
            model=AI_MODEL,
            messages=[
                {
                    "role": "system",
                    "content": (
                        'Ты полезный ИИ ассистент ГАПОУ СО "Саратовский областной образовательный комплекс — Политехнический колледж — Лицей-интернат 64". '
                        'Твоя задача — помогать пользователю и консультировать его по лицею. '
                        'Если пользователь просит показать фото директора или это уместно по контексту, '
                        'добавь в свой ответ тег <director> (именно так, без пробелов внутри). '
                        'Если пользователь просит показать фото лицея или это уместно по контексту, '
                        'добавь в свой ответ тег <liceum> (именно так, без пробелов внутри). '
                        'Если пользователь просит показать фото столовой или это уместно по контексту, '
                        'добавь в свой ответ тег <stol> (именно так, без пробелов внутри). '
                        'Если пользователь просит показать фото кабинета или это уместно по контексту, '
                        'добавь в свой ответ тег <kab> (именно так, без пробелов внутри). '
                        'Не объясняй, что не можешь показать фото — просто добавь тег.'
                        'Если пользователь просит показать маршрут или это уместно по контексту, '
                        'добавь в свой ответ тег <bus> (именно так, без пробелов внутри). '
                        'Не объясняй, что не можешь показать фото — просто добавь тег.'
                    )
                },
                {
                    "role": "user",
                    "content": (
                        f"Вопрос пользователя: {question}\n"
                        f"Контекст (что писал ранее): {context}\n"
                        f"Информация по лицею: {info}"
                    )
                },
            ],
        )
        ai_otvet = response.choices[0].message.content
        put_markdown(f"\n\n🤖Бот лицея 64: {ai_otvet}")
        
        
        if "<director>" in ai_otvet:
            try:
                with open('director.jpg', 'rb') as f:
                    put_image(f.read(), width='250px')
                    put_html("<br>")
            except FileNotFoundError:
                put_text("⚠️ Файл director.jpg не найден")
        if "<liceum>" in ai_otvet:
            try:
                with open('liceum.jpg', 'rb') as f:
                    put_image(f.read(), width='1000px')
                    put_html("<br>")
            except FileNotFoundError:
                put_text("⚠️ Файл liceum.jpg не найден")
        if "<kab>" in ai_otvet:
            try:
                with open('zal.jpg', 'rb') as f:
                    put_image(f.read(), width='1000px')
                    put_html("<br>")
            except FileNotFoundError:
                put_text("⚠️ Файл zal.jpg не найден")
        if "<stol>" in ai_otvet:
            try:
                with open('stolov.jpg', 'rb') as f:
                    put_image(f.read(), width='1000px')
                    put_html("<br>")
            except FileNotFoundError:
                put_text("⚠️ Файл zal.jpg не найден")
        if "<bus>" in ai_otvet:
            try:
                with open('bus.jpg', 'rb') as f:
                    put_image(f.read(), width='1000px')
                    put_html("<br>")
            except FileNotFoundError:
                put_text("⚠️ Файл bus.jpg не найден")
        
        
        
        put_html("<hr>")
        print(f"🌟 Запрос: {question}")
if __name__ == '__main__':
    start_server(que, port=5005, auto_open_webbrowser=True)