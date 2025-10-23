from selenium import webdriver
from selenium.webdriver.common.by import By
import time

# 1️⃣ Open Cookie Clicker
driver = webdriver.Chrome()
driver.get("https://ozh.github.io/cookieclicker/")

print("🌐 Loading game...")
time.sleep(8)

# 2️⃣ Select English
try:
    driver.find_element(By.ID, "langSelect-EN").click()
    print("✅ Selected English")
except:
    print("⚠️ Please click English manually if popup appears")

time.sleep(5)

# 3️⃣ Find cookie
cookie = driver.find_element(By.ID, "bigCookie")

# 4️⃣ Set timer (5 minutes)
start_time = time.time()
timeout = start_time + 5 * 60
next_check = time.time() + 5

print("🍪 Bot started! Clicking cookie...\n")

# 5️⃣ Main loop
while time.time() < timeout:
    cookie.click()

    # Check every 5 seconds
    if time.time() > next_check:
        next_check = time.time() + 5

        # Get cookie count
        money_text = driver.find_element(By.ID, "cookies").text.split(" ")[0]
        money = int(money_text.replace(",", ""))

        # Get all items and prices
        prices = driver.find_elements(By.CSS_SELECTOR, ".price")
        products = driver.find_elements(By.CSS_SELECTOR, ".productName")

        affordable = {}

        for price_el, product_el in zip(prices, products):
            price_text = price_el.text

            if price_text == "":
                continue  # skip locked or empty items

            try:
                price = int(price_text)
            except ValueError:
                continue

            if money >= price:
                affordable[price] = product_el

        # Buy the most expensive affordable item
        if affordable:
            highest_price = max(affordable.keys())
            try:
                affordable[highest_price].click()
            except:
                driver.execute_script("arguments[0].click();", affordable[highest_price])
            print(f"💸 Bought upgrade for {highest_price} cookies!")

# 6️⃣ Done
print("\n🎉 Time’s up! Bot stopped.")
print("📊 Final:", driver.find_element(By.ID, "cookies").text)

driver.quit()
