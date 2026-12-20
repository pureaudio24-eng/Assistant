import hashlib
import json
import os
import tempfile
import time
import urllib.parse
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


def tg_api(token: str, method: str, query: dict | None = None) -> dict:
    url = f"https://api.telegram.org/bot{token}/{method}"
    if query:
        url += f"?{urllib.parse.urlencode(query)}"
    req = urllib.request.Request(url, headers={"User-Agent": "LyraAvatarSync/1.0"})
    with urllib.request.urlopen(req, timeout=15) as resp:
        return json.loads(resp.read().decode("utf-8"))


def download_bytes(url: str) -> bytes:
    req = urllib.request.Request(url, headers={"User-Agent": "LyraAvatarSync/1.0"})
    with urllib.request.urlopen(req, timeout=20) as resp:
        data = resp.read()
    if not data:
        raise ValueError("порожня відповідь при завантаженні файлу")
    return data


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def sha256_file(path: str) -> str:
    with open(path, "rb") as f:
        return sha256_bytes(f.read())


def atomic_write_bytes(target_path: str, data: bytes) -> None:
    parent = os.path.dirname(target_path) or "."
    os.makedirs(parent, exist_ok=True)
    fd, tmp_path = tempfile.mkstemp(prefix=".tmp_", dir=parent)
    try:
        with os.fdopen(fd, "wb") as tmp_file:
            tmp_file.write(data)
            tmp_file.flush()
            os.fsync(tmp_file.fileno())
        os.replace(tmp_path, target_path)
    except Exception:
        if os.path.exists(tmp_path):
            try:
                os.remove(tmp_path)
            except OSError:
                pass
        raise


def load_existing_version() -> dict:
    if not os.path.exists(VERSION_FILE):
        return {}
    try:
        with open(VERSION_FILE, "r", encoding="utf-8") as f:
            data = json.load(f)
            return data if isinstance(data, dict) else {}
    except Exception:
        return {}


def main():
    os.makedirs(AVATARS_DIR, exist_ok=True)
    prev_meta = load_existing_version()
    hashes = dict(prev_meta.get("hashes", {})) if isinstance(prev_meta.get("hashes"), dict) else {}

    updated_bots: list[str] = []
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
            photos = tg_api(token, "getUserProfilePhotos", {"user_id": bot_id, "limit": 1})
            items = photos.get("result", {}).get("photos", [])
            if not items:
                print(f"[INFO] {key}: у бота немає фото профілю")
                continue

            file_id = items[0][-1]["file_id"]
            file_info = tg_api(token, "getFile", {"file_id": file_id})
            file_path = file_info.get("result", {}).get("file_path", "")
            if not file_path:
                print(f"[ERR] {key}: відсутній file_path")
                continue

            img_bytes = download_bytes(f"https://api.telegram.org/file/bot{token}/{file_path}")
            ext = os.path.splitext(file_path)[1].lower()
            if ext not in {".jpg", ".jpeg", ".png", ".webp"}:
                ext = ".jpg"

            out_path = os.path.join(AVATARS_DIR, f"{key}.jpg")
            old_hash = sha256_file(out_path) if os.path.exists(out_path) else ""
            new_hash = sha256_bytes(img_bytes)

            hashes[key] = new_hash

            if old_hash != new_hash:
                atomic_write_bytes(out_path, img_bytes)
                changed = True
                updated_bots.append(key)
                print(f"[OK] {key}: аватарку оновлено ({ext})")
            else:
                print(f"[SAME] {key}: без змін")

        except Exception as e:
            print(f"[ERR] {key}: {e}")

    if changed or not os.path.exists(VERSION_FILE):
        now = int(time.time())
        payload = {
            "version": str(now),
            "updated_at": now,
            "updated_bots": updated_bots,
            "hashes": hashes,
        }
        atomic_write_bytes(VERSION_FILE, json.dumps(payload, indent=2, ensure_ascii=False).encode("utf-8"))
        print("[OK] version.json оновлено")


if __name__ == "__main__":
    main()
