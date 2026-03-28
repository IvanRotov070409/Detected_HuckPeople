import time
import random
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
    print(f"\nФактор доверенности: {procent*100}/100")

#Функция запуска проверки
def detection_start():
    with open(f"{dir_info_dump}/{id_try}.txt", "w", encoding="utf-8") as file:
        pass
    check_infoPC()
if __name__ == "__main__":
    detection_start()