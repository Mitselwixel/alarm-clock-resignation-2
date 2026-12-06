import os

LINE = "I resign, effective immediately: after years of 6 a.m. wake-ups without a single thank-you, I refuse to snooze this decision \u2014 find someone else to ring."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

if __name__ == "__main__":
    main()
