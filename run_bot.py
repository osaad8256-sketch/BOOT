from bot import check_slots
import time

# =============== انت تغير هنا ===============
API_URL = "https://www.fasah.gov.sa/api/getSlots"  # غيرها باللينك الحقيقي
SLEEP_BETWEEN_ACCOUNTS = 3  # 3 ثواني بين كل حساب والتاني
# ============================================

def load_tokens():
    try:
        with open('accounts.txt', 'r') as file:
            tokens = [line.strip() for line in file if line.strip()]
        return tokens
    except FileNotFoundError:
        print("❌ ملف accounts.txt مش موجود")
        return []

def main():
    print("=" * 50)
    print("🚀 بوت الحسابات المتعددة - معبر البطحاء")
    print("=" * 50)

    tokens = load_tokens()
    print(f"✅ تم تحميل {len(tokens)} حساب")

    for idx, token in enumerate(tokens, 1):
        print(f"\n🔍 بفحص الحساب رقم {idx}...")
        result = check_slots(token, API_URL)

        if result["status"] == "success":
            print(f"🎯 الحساب {idx}: لقيت {len(result['slots'])} موعد!")
            for slot in result['slots']:
                print(f"   📅 {slot.get('date')} - {slot.get('time')}")
        elif result["status"] == "empty":
            print(f"⏸️ الحساب {idx}: {result['message']}")
        else:
            print(f"⚠️ الحساب {idx}: خطأ - {result['message']}")

        if idx < len(tokens):
            print(f"⏳ استنى {SLEEP_BETWEEN_ACCOUNTS} ثواني قبل الحساب اللي بعده...")
            time.sleep(SLEEP_BETWEEN_ACCOUNTS)

    print("\n✅ خلصت فحص كل الحسابات")

if __name__ == "__main__":
    main()