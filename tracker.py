import requests
import time
import sys
import os
from datetime import datetime

SESSION_TOKEN = os.getenv("OPENAI_SESSION_TOKEN")
CHECK_INTERVAL = 30 

def get_current_balance():
    url = "https://api.openai.com/v1/dashboard/billing/credit_grants"
    headers = {
        "Authorization": f"Bearer {SESSION_TOKEN}",
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
    }
    
    try:
        response = requests.get(url, headers=headers, timeout=10)
        if response.status_code == 200:
            data = response.json()
            return float(data.get('total_available', 0.0))
        else:
            return None
    except:
        return None

def main():
    print("--- OpenAI Live Cost Monitoring ---")
    
    if not SESSION_TOKEN:
        print("خطا: توکن یافت نشد! لطفا متغیر محیطی OPENAI_SESSION_TOKEN را تنظیم کنید.")
        return

    last_balance = get_current_balance()

    if last_balance is None:
        print("خطا در اتصال اولیه! لطفا اعتبار توکن یا اینترنت خود را بررسی کنید.")
        return

    print(f"موجودی اولیه: ${last_balance:.4f}")
    print("منتظر تغییرات هستم...")
    print("-" * 30)

    try:
        while True:
            sys.stdout.write(".")
            sys.stdout.flush()
            
            time.sleep(CHECK_INTERVAL)
            
            current_balance = get_current_balance()
            
            if current_balance is None:
                continue
            
            if current_balance != last_balance:
                cost = last_balance - current_balance
                timestamp = datetime.now().strftime("%H:%M:%S")
                
                print("\n") 
                print("!" * 20)
                print(f"زمان: {timestamp}")
                
                if cost > 0:
                    print(f"هزینه کسر شده: -${cost:.4f}") 
                else:
                    print(f"افزایش اعتبار: +${abs(cost):.4f}")
                
                print(f"موجودی جدید:    ${current_balance:.4f}")
                print("!" * 20)
                print("\nادامه مانیتورینگ...", end="")
                
                last_balance = current_balance

    except KeyboardInterrupt:
        print("\nمانیتورینگ متوقف شد.")

if __name__ == "__main__":
    main()