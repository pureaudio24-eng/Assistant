import hashlib
import json
import os
import time
import urllib.request

BOTS = {
    "overdrive": os.environ.get("TOKEN_OVERDRIVE", "").strip(),
    "chat_manager": os.environ.get("TOKEN_CHAT_MANAGER", "").strip(),
    "emerald": os.environ.get("TOKEN_EMERALD", "").strip(),
    "orbit": os.environ.get("TOKEN_ORBIT", "").strip(),
    "glow": os.environ.get("TOKEN_GLOW", "").strip(),
    "spark": os.environ.get("TOKEN_SPARK", "").strip(),
    "cosmos": os.environ.get("TOKEN_COSMOS", "").strip(),
}

AVATARS_DIR = "avatars"
VERSION_FILE = os.path.join(AVATARS_DIR, "version.json")


def tg_api(token: str, method: str, params: str = "") -> dict:
    url = f"https://api.telegram.org/bot{token}/{method}"
    if params:
        url += f"?{params}"
    with urllib.request.urlopen(url, timeout=15) as resp:
        return json.loads(resp.read().decode("utf-8"))


def download_bytes(url: str) -> bytes:
    with urllib.request.urlopen(url, timeout=20) as resp:
        return resp.read()


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def main():
    os.makedirs(AVATARS_DIR, exist_ok=True)
    changed = False

    for key, token in BOTS.items():
        if not token:
            print(f"[SKIP] {key}: токен не задано")
            continue

        try:
            me = tg_api(token, "getMe")
            if not me.get("ok"):
                print(f"[ERR] {key}: getMe failed")
                continue

            bot_id = me["result"]["id"]
            photos = tg_api(token, "getUserProfilePhotos", f"user_id={bot_id}&limit=1")
            items = photos.get("result", {}).get("photos", [])
            if not items:
                print(f"[INFO] {key}: у бота немає фото профілю")
                continue

            # Беремо найкращу якість першого фото
            file_id = items[0][-1]["file_id"]
            file_info = tg_api(token, "getFile", f"file_id={file_id}")
            file_path = file_info["result"]["file_path"]

            img_bytes = download_bytes(f"https://api.telegram.org/file/bot{token}/{file_path}")
            out_path = os.path.join(AVATARS_DIR, f"{key}.jpg")

            old_hash = sha256(open(out_path, "rb").read()) if os.path.exists(out_path) else ""
            new_hash = sha256(img_bytes)

            if old_hash != new_hash:
                with open(out_path, "wb") as f:
                    f.write(img_bytes)
                changed = True
                print(f"[OK] {key}: аватарку оновлено")
            else:
                print(f"[SAME] {key}: без змін")

        except Exception as e:
            print(f"[ERR] {key}: {e}")

    if changed or not os.path.exists(VERSION_FILE):
        with open(VERSION_FILE, "w", encoding="utf-8") as f:
            json.dump({"version": str(int(time.time()))}, f, indent=2)
        print("[OK] version.json оновлено")


if __name__ == "__main__":
    main()
