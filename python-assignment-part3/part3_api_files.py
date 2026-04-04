# -------------------------------
# IMPORTS
# -------------------------------
import requests
from datetime import datetime


# -------------------------------
# this function is used to store errors in a file
# -------------------------------
# this function saves errors into a file with timestamp
def log_error(function_name, error_type, message):
    with open("error_log.txt", "a", encoding="utf-8") as f:
        current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        f.write(f"[{current_time}] ERROR in {function_name}: {error_type} — {message}\n")


# -------------------------------
# TASK 1: FILE WRITE + READ
# -------------------------------


notes = [
    "Topic 1: Variables store data. Python is dynamically typed.",
    "Topic 2: Lists are ordered and mutable.",
    "Topic 3: Dictionaries store key-value pairs.",
    "Topic 4: Loops automate repetitive tasks.",
    "Topic 5: Exception handling prevents crashes."
]

# write file
with open("python_notes.txt", "w", encoding="utf-8") as f:
    for line in notes:
        f.write(line + "\n")

print("File created successfully.")

# append extra lines
with open("python_notes.txt", "a", encoding="utf-8") as f:
    f.write("Topic 6: Functions help reuse code.\n")
    f.write("Topic 7: APIs connect applications.\n")

print("Lines appended.")

# read file
print("\nFile content:")
with open("python_notes.txt", "r", encoding="utf-8") as f:
    lines = f.readlines()
    for i, line in enumerate(lines, start=1):
        print(f"{i}. {line.strip()}")

print("Total lines:", len(lines))

# keyword search
keyword = input("\nEnter a keyword to search: ").lower()
found = False

for line in lines:
    if keyword in line.lower():
        print(line.strip())
        found = True

if not found:
    print("No matching lines found.")


# -------------------------------
# TASK 2: API INTEGRATION
# -------------------------------

print("\nGetting product data from API...\n")

try:
    response = requests.get("https://dummyjson.com/products?limit=20", timeout=5)
    data = response.json()

    print("ID | Title | Category | Price | Rating")
    print("-" * 60)

    products_list = data["products"]

    for p in products_list:
        print(f"{p['id']} | {p['title']} | {p['category']} | ${p['price']} | {p['rating']}")

    # filter products
    filtered = [p for p in products_list if p["rating"] >= 4.5]
    filtered.sort(key=lambda x: x["price"], reverse=True)

    print("\nFiltered Products (rating >= 4.5):")
    for p in filtered:
        print(f"{p['title']} - ${p['price']} - {p['rating']}")

except requests.exceptions.ConnectionError:
    print("Connection failed.")
    log_error("fetch_products", "ConnectionError", "No internet connection")

except requests.exceptions.Timeout:
    print("Request timed out.")
    log_error("fetch_products", "Timeout", "API took too long")

except Exception as e:
    print("Unexpected error:", e)
    log_error("fetch_products", "UnexpectedError", str(e))


# -------------------------------
# TASK 2 (CATEGORY SEARCH)
# -------------------------------

print("\nFetching laptops...\n")

try:
    response = requests.get("https://dummyjson.com/products/category/laptops", timeout=5)
    laptops = response.json()["products"]

    for item in laptops:
        print(f"{item['title']} - ${item['price']}")

except Exception as e:
    log_error("fetch_laptops", "Error", str(e))


# -------------------------------
# TASK 2 (POST REQUEST)
# -------------------------------

print("\nSending POST request...\n")

try:
    payload = {
        "title": "My Custom Product",
        "price": 999,
        "category": "electronics",
        "description": "A product I created via API"
    }

    response = requests.post("https://dummyjson.com/products/add", json=payload, timeout=5)
    print("POST Response:", response.json())

except Exception as e:
    log_error("post_product", "Error", str(e))


# -------------------------------
# TASK 3: EXCEPTION HANDLING
# -------------------------------

def safe_divide(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        return "Error: Cannot divide by zero"
    except TypeError:
        return "Error: Invalid input types"

print("\nDivide Tests:")
print(safe_divide(10, 2))
print(safe_divide(10, 0))
print(safe_divide("ten", 2))


def read_file_safe(filename):
    try:
        with open(filename, "r") as f:
            return f.read()
    except FileNotFoundError:
        print(f"Error: File '{filename}' not found.")
        log_error("read_file", "FileNotFoundError", filename)
    finally:
        print("File operation attempt complete.")

print(read_file_safe("python_notes.txt"))
print(read_file_safe("ghost_file.txt"))


# -------------------------------
# TASK 4: LOGGING ERRORS
# -------------------------------

print("\n--- Logging Errors ---")

# force connection error
try:
    requests.get("https://this-host-does-not-exist-xyz.com/api", timeout=5)
except requests.exceptions.ConnectionError:
    print("Connection failed (simulated).")
    log_error("fetch_products", "ConnectionError", "No connection could be made")

# force 404 error
try:
    response = requests.get("https://dummyjson.com/products/999", timeout=5)
    if response.status_code != 200:
        print("Product not found (simulated).")
        log_error("lookup_product", "HTTPError", "404 Not Found for product ID 999")
except Exception as e:
    log_error("lookup_product", "UnexpectedError", str(e))


# -------------------------------
# SHOW ERROR LOG FILE
# -------------------------------

print("\nError Log Content:\n")

try:
    with open("error_log.txt", "r", encoding="utf-8") as f:
        print(f.read())
except:
    print("No logs found")
