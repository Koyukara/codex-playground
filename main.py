import json
import os
from datetime import datetime

DATA_FILE = "todos.json"

def load_tasks():
    if not os.path.exists(DATA_FILE):
        return []
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            data = json.load(f)
            return data if isinstance(data, list) else []
    except (json.JSONDecodeError, OSError):
        return []

def save_tasks(tasks):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(tasks, f, ensure_ascii=False, indent=2)

def now_str():
    return datetime.now().strftime("%Y-%m-%d %H:%M")

def add_task(tasks):
    title = input("Görev: ").strip()
    if not title:
        print("Boş görev eklenmez.")
        return
    tasks.append({
        "title": title,
        "done": False,
        "created_at": now_str()
    })
    save_tasks(tasks)
    print("Eklendi.")

def list_tasks(tasks):
    if not tasks:
        print("Liste boş.")
        return
    for i, t in enumerate(tasks, 1):
        status = "✅" if t.get("done") else "⬜"
        created = t.get("created_at", "")
        print(f"{i}. {status} {t.get('title','')}  ({created})")

def toggle_done(tasks):
    list_tasks(tasks)
    if not tasks:
        return
    s = input("Tamamlandı/geri al (numara): ").strip()
    if not s.isdigit():
        print("Geçersiz numara.")
        return
    idx = int(s) - 1
    if idx < 0 or idx >= len(tasks):
        print("Aralık dışı.")
        return
    tasks[idx]["done"] = not tasks[idx].get("done", False)
    save_tasks(tasks)
    print("Güncellendi.")

def delete_task(tasks):
    list_tasks(tasks)
    if not tasks:
        return
    s = input("Sil (numara): ").strip()
    if not s.isdigit():
        print("Geçersiz numara.")
        return
    idx = int(s) - 1
    if idx < 0 or idx >= len(tasks):
        print("Aralık dışı.")
        return
    removed = tasks.pop(idx)
    save_tasks(tasks)
    print(f"Silindi: {removed.get('title','')}")

def clear_done(tasks):
    before = len(tasks)
    tasks[:] = [t for t in tasks if not t.get("done")]
    save_tasks(tasks)
    print(f"Temizlendi. Silinen tamamlanmış görev: {before - len(tasks)}")

def menu():
    print("\n=== TODO ===")
    print("1) Listele")
    print("2) Ekle")
    print("3) Tamamlandı/geri al")
    print("4) Sil")
    print("5) Tamamlananları temizle")
    print("0) Çıkış")

def main():
    tasks = load_tasks()
    while True:
        menu()
        choice = input("Seçim: ").strip()
        if choice == "1":
            list_tasks(tasks)
        elif choice == "2":
            add_task(tasks)
        elif choice == "3":
            toggle_done(tasks)
        elif choice == "4":
            delete_task(tasks)
        elif choice == "5":
            clear_done(tasks)
        elif choice == "0":
            print("Çıkış.")
            break
        else:
            print("Geçersiz seçim.")

if __name__ == "__main__":
    main()
