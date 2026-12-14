
import os
import time
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError("GROQ_API_KEY topilmadi. .env faylni tekshiring.")

client = Groq(api_key=api_key)

# RAV AI foydalanadigan modellar
QWEN = "qwen/qwen3.8-27b"
GPT_OSS = "openai/gpt-oss-120b"



def model_tanlash(savol):
    """Savol mazmuniga qarab mos modelni tanlaydi."""

    matn = savol.lower().strip()

    dasturlash = [
        "python", "kod yoz", "dastur yarat", "programming",
        "javascript", "html", "css", "debug", "xatolikni tuzat",
        "error", "function", "funksiya", "algoritm",
        "код", "программирование", "исправь ошибку"
    ]

    matematika = [
        "hisoblab ber", "hisobla", "matematika", "formula",
        "tenglama", "calculate", "equation", "math",
        "masalani yech", "реши", "уравнение"
    ]

    murakkab = [
        "chuqur tahlil", "tahlil qilib ber", "taqqoslab ber",
        "afzallik va kamchilik", "strategiya", "arxitektura",
        "loyiha rejasini tuz", "batafsil tahlil",
        "analyze", "compare", "strategy"
    ]

    if any(s in matn for s in dasturlash):
        return GPT_OSS

    if any(s in matn for s in matematika):
        return GPT_OSS

    if any(s in matn for s in murakkab):
        return GPT_OSS

    return QWEN




def ai_javob(messages):
    """Mos modelni tanlaydi, qayta urinadi va zaxira modelga o'tadi."""

    savol = ""

    for xabar in reversed(messages):
        if xabar.get("role") == "user":
            savol = str(xabar.get("content", ""))
            break

    tanlangan = model_tanlash(savol)

    if tanlangan == QWEN:
        modellar = [QWEN, GPT_OSS]
    else:
        modellar = [GPT_OSS, QWEN]

    oxirgi_xato = None

    for index, model_nomi in enumerate(modellar):

        if index == 0:
            print(f"RAV AI asosiy model: {model_nomi}")
        else:
            print(f"RAV AI zaxira model: {model_nomi}")

        for urinish in range(2):
            try:
                print(f"Urinish: {urinish + 1}/2")

                response = client.chat.completions.create(
                    model=model_nomi,
                    messages=messages,
                    max_tokens=2048,
                )

                javob = response.choices[0].message.content

                if javob and javob.strip():
                    return javob

                oxirgi_xato = RuntimeError(
                    f"{model_nomi} bo'sh javob qaytardi."
                )

            except Exception as xato:
                oxirgi_xato = xato
                print(f"{model_nomi} xatoligi: {xato}")

            if urinish == 0:
                print("2 soniya kutilyapti...")
                time.sleep(2)

        print(f"{model_nomi} ishlamadi. Keyingi model sinab ko'riladi.")

    raise RuntimeError(
        f"Hech qaysi AI modeli javob bermadi: {oxirgi_xato}"
    )
