
import os
import time
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError("GROQ_API_KEY topilmadi. .env faylni tekshiring.")

client = Groq(api_key=api_key)

# RAV AI modellari
GPT_OSS_120B = "openai/gpt-oss-120b"
GPT_OSS_20B = "openai/gpt-oss-20b"


def model_tanlash(savol):
    """Savol mazmuniga qarab asosiy modelni tanlaydi."""

    return GPT_OSS_120B


def ai_javob(messages):
    """Asosiy model va zaxira model orqali javob beradi."""

    modellar = [GPT_OSS_120B, GPT_OSS_20B]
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
