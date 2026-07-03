import os
import json

def extract_conversations(log_filepath):
    if not os.path.exists(log_filepath):
        print(f"[-] File log {log_filepath} tidak ditemukan.")
        return

    print(f"[+] Mengekstrak data dari {log_filepath}...")
    dataset = []

    with open(log_filepath, 'r') as f:
        for line in f:
            if "USER:" in line and "BOT:" in line:
                try:
                    parts = line.split("|")
                    user_text = parts[0].replace("USER:", "").strip()
                    bot_text = parts[1].replace("BOT:", "").strip()
                    dataset.append({"prompt": user_text, "response": bot_text})
                except IndexError:
                    continue

    output_file = "lunar_dataset.json"
    with open(output_file, 'w') as out:
        json.dump(dataset, out, indent=4)

    print(f"[+] Berhasil membuat {output_file} dengan {len(dataset)} pasang data.")

if __name__ == "__main__":
    print("=== Lunar Local Dataset Scraper ===")
    if not os.path.exists("chat.log"):
        with open("chat.log", "w") as f:
            f.write("USER: halo apa kabar? | BOT: Halo! Ada yang bisa saya bantu?\n")
            f.write("USER: cara reset git remote | BOT: Gunakan perintah git remote set-url origin.\n")

    extract_conversations("chat.log")
