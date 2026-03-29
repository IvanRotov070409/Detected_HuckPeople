import time
import psutil
import random
import requests
import geoip2.webservice
import bad_peocesses
from Systeminfo.system_Info import SystemInfo #Сбор данных о компьютере

#Иницилизация всех классов для работы
dir_info_dump = "log"
procent = 1
sys_info = SystemInfo()
id_try = str(random.randint(300000, 999999))

all_info = sys_info.get_all_info()

#Первая функция, получающая информацию о компьютере
def check_infoPC():
    global procent
    print("Проверка данных компьютера...")
    bad_items_sis = {
        "hight": [
            "Kali Linux",
            "Parrot Security OS",
            "BlackArch Linux",
            "Tails",
            "Whonix",
        ],
        "light": [
            "Ubuntu",
            "Debian",
            "Fedora",
            "macOS"
        ]
    }

    info = {
        "Name": all_info['System Information']["Node Name"],
        "System": all_info['System Information']["System"],
        "Processor": all_info['System Information']["Processor"],
        "CPU": all_info['System Information']["Available CPU Cores"]
    }
    for key, value in info.items():
        print(f"{key}: {value}")
    if info["System"] in bad_items_sis["hight"]:
        procent -= 0.05
    elif info["System"] in bad_items_sis["light"]:
        procent -= 0.03
    time.sleep(2)
    check_IP()

#Проверка IP адреса компьютера
def check_IP():
    global procent
    print("\nСведения IP адреса...")
    ip_info = requests.get("https://api.ipify.org").text
    print(ip_info)
    url = f"http://ip-api.com/json/{ip_info}?lang=ru"
    response = requests.get(url)
    list_data = response.json()
    data = {
        "Страна": f"{list_data['country']} ({list_data['countryCode']})",
        "Город": f"{list_data['city']} ({list_data['region']})"
    }
    for key, value in data.items():
        print(f"{key}: {value}")
    if list_data['country'] != "Россия":
        procent -= 0.1
    get_processes()

#Проверка процессов компьютера
def get_processes():
    global procent
    print("\nПроверка процессов компьютера...\n")
    sum_bad_processes = 0
    dangerous_processes = bad_peocesses.get_processes()
    processes = psutil.process_iter()
    for process in processes:
        for i in range(len(dangerous_processes)):
            if dangerous_processes[i] in process.name().lower():
                print(process.name())
                sum_bad_processes+=1
    procent -= sum_bad_processes/100*1.3
    print(f"\nФактор доверенности: {int(procent * 100)}/100")

#Функция запуска проверки
def detection_start():
    with open(f"{dir_info_dump}/{id_try}.txt", "w", encoding="utf-8") as file:
        pass
    check_infoPC()

if __name__ == "__main__":
    detection_start()