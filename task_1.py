import queue
import time
import random

# створюємо чергу заявок
requests_queue = queue.Queue()
request_id = 0  # лічильник заявок

def generate_request():
    """
    Генерує нову заявку та додає її до черги
    """
    global request_id
    request_id += 1
    request = f"Заявка №{request_id}"
    requests_queue.put(request)
    print(f"[+] Створено {request}")

def process_request():
    """
    Обробляє заявку з черги, якщо вона є
    """
    if not requests_queue.empty():
        request = requests_queue.get()
        print(f"[✔️] Обробляється {request}")
    else:
        print("[!] Черга порожня, немає заявок для обробки")

def main():
    """
    Головний цикл програми
    """
    print("Система обробки заявок (натисніть Ctrl+C для виходу)\n")
    try:
        while True:
            generate_request()
            process_request()
            time.sleep(random.uniform(0.5, 1.5))  # імітація часу роботи
    except KeyboardInterrupt:
        print("\n[!] Програму зупинено користувачем.")

if name == "main":
    main()