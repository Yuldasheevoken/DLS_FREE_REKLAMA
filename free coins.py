import pyautogui
import time
import keyboard
import json
import os
import sys

# ==========================================================
# 📂 CONFIGURATION & PATHS
# ==========================================================
DOCS_PATH = os.path.join(os.path.expanduser('~'), 'Documents', 'YuldashevDev_Bot')
if not os.path.exists(DOCS_PATH): os.makedirs(DOCS_PATH)
CONFIG_FILE = os.path.join(DOCS_PATH, "yuldashev_config_v7.json")

def save_config(data):
    try:
        with open(CONFIG_FILE, "w", encoding='utf-8') as f:
            json.dump(data, f, indent=4)
    except Exception as e: print(f"❌ Config xatosi: {e}")

def load_config():
    if os.path.exists(CONFIG_FILE):
        try:
            with open(CONFIG_FILE, "r", encoding='utf-8') as f: return json.load(f)
        except: return None
    return None

def get_point(msg):
    print(f"👉 [{msg}] ustiga boring va 'S' bosing...")
    while True:
        if keyboard.is_pressed('s'):
            pos = pyautogui.position()
            print(f"📍 OK: X={pos.x}, Y={pos.y}")
            time.sleep(0.8)
            return {"x": pos.x, "y": pos.y}

# ==========================================================
# 💰 SMART CALCULATOR ENGINE
# ==========================================================
def start_smart_bot(p):
    print("\n" + "="*40)
    try:
        current_gold = int(input("💰 Hozirda nechta tangangiz bor? "))
        target_gold = int(input("🎯 Nechta tangaga yetkazmoqchisiz? "))
    except ValueError:
        print("❌ Iltimos, faqat son kiriting!")
        return

    needed_gold = target_gold - current_gold
    
    if needed_gold <= 0:
        print("✅ Siz allaqachon maqsadga erishgansiz!")
        return

    # Har bir reklamadan 30 tanga
    ads_needed = (needed_gold // 30) + (1 if needed_gold % 30 > 0 else 0)
    
    print(f"\n📊 Hisobot:")
    print(f"   - Kerakli tanga: {needed_gold}")
    print(f"   - Jami reklamalar: {ads_needed} marta")
    print(f"   - Taxminiy vaqt: {ads_needed * 6} minut")
    print(f"\n🚀 Ishni boshlaymizmi? (y/n): ")
    
    if input().lower() != 'y': return

    print("\n⌛ 5 soniyadan keyin boshlanadi... AnyDesk-ni oching!")
    time.sleep(5)

    ads_done = 0
    while ads_done < ads_needed:
        try:
            ads_done += 1
            current_balance = current_gold + (ads_done * 30)
            
            print(f"\n🔄 Reklama #{ads_done} boshlandi...")
            print(f"📈 Joriy progress: {current_balance} / {target_gold}")

            # 1-Bosqich: DLS Icon
            time.sleep(5)
            pyautogui.click(p["dls_icon"]["x"], p["dls_icon"]["y"])
            time.sleep(60) 

            # 2-Bosqich: Reklama
            time.sleep(5)
            pyautogui.click(p["reklama"]["x"], p["reklama"]["y"])
            time.sleep(45)

            # 3-Bosqich: Back (<)
            time.sleep(5)
            pyautogui.click(p["back_btn"]["x"], p["back_btn"]["y"])
            time.sleep(3)

            # 4-Bosqich: Menu (Hotkey)
            time.sleep(5)
            pyautogui.hotkey('ctrl', 'shift', 'alt', 'f7') 
            time.sleep(4) 

            # 5-Bosqich: Close All
            time.sleep(5)
            pyautogui.click(p["close_all"]["x"], p["close_all"]["y"])
            
            # Agar maqsadga yetgan bo'lsa, dam olishni kutmasdan tugatadi
            if ads_done >= ads_needed:
                print(f"\n🏆 TABRIKLAYMIZ! Maqsadga erishildi: {current_balance} tanga!")
                break

            # 6-Bosqich: 4 minut dam
            print(f"😴 Dam olish (4 min)...")
            for i in range(240, 0, -1):
                if keyboard.is_pressed('esc'): 
                    print("\n🛑 To'xtatildi.")
                    return
                time.sleep(1)

        except Exception as e:
            print(f"❌ Xato: {e}")
            break

# ==========================================================
# RUN
# ==========================================================
if __name__ == "__main__":
    print(f"--- YULDAHSEVDEV SMART GOLD V7.0 ---")
    points = load_config()
    
    if points:
        print("📂 Oldingi koordinatalar topildi.")
        if input("Ularni ishlatamizmi? (y/n): ").lower() != 'y':
            points = None

    if not points:
        points = {}
        points["dls_icon"] = get_point("1. DLS Ikonkasi")
        points["reklama"] = get_point("2. Reklama tugmasi")
        points["back_btn"] = get_point("3. < Orqaga tugmasi")
        points["close_all"] = get_point("4. 'Закрыть все' tugmasi")
        save_config(points)
    
    start_smart_bot(points)
    input("\nDastur yakunlandi. Enter bosing...")