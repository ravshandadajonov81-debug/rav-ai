from dotenv import load_dotenv
load_dotenv()

import os
from pymongo import MongoClient
from datetime import datetime, timezone

MONGO_URI = os.environ.get("MONGO_URI", "")
_mongo_client = MongoClient(MONGO_URI) if MONGO_URI else None
_db = _mongo_client["ravai"] if _mongo_client else None
_foydalanuvchilar = _db["foydalanuvchilar"] if _db is not None else None


def foydalanuvchini_saqla(chat_id, ism=None, shahar=None, mavzu=None):
    if _foydalanuvchilar is None:
        return
    chat_id = str(chat_id)
    hujjat = _foydalanuvchilar.find_one({"chat_id": chat_id})
    if hujjat is None:
        hujjat = {
            "chat_id": chat_id,
            "ism": "",
            "shaharlar": {},
            "mavzular": {},
            "oxirgi_faollik": None,
        }

    if ism:
        hujjat["ism"] = ism
    if shahar:
        shahar_key = shahar.strip().lower()
        hujjat["shaharlar"][shahar_key] = hujjat["shaharlar"].get(shahar_key, 0) + 1
    if mavzu:
        hujjat["mavzular"][mavzu] = hujjat["mavzular"].get(mavzu, 0) + 1

    hujjat["oxirgi_faollik"] = datetime.now(timezone.utc).isoformat()

    _foydalanuvchilar.update_one(
        {"chat_id": chat_id},
        {"$set": hujjat},
        upsert=True,
    )


def foydalanuvchi_malumoti(chat_id):
    if _foydalanuvchilar is None:
        return None
    return _foydalanuvchilar.find_one({"chat_id": str(chat_id)})


def sevimli_shahar_olish(chat_id):
    hujjat = foydalanuvchi_malumoti(chat_id)
    if not hujjat or not hujjat.get("shaharlar"):
        return None
    shaharlar = hujjat["shaharlar"]
    return max(shaharlar, key=shaharlar.get)


def sevimli_mavzu_olish(chat_id):
    hujjat = foydalanuvchi_malumoti(chat_id)
    if not hujjat or not hujjat.get("mavzular"):
        return None
    mavzular = hujjat["mavzular"]
    return max(mavzular, key=mavzular.get)


def ism_olish(chat_id):
    hujjat = foydalanuvchi_malumoti(chat_id)
    return hujjat.get("ism") if hujjat else None