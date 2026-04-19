from time import sleep
import os
import logging
import msvcrt
import ctypes
from colorama import Fore, init
init(autoreset=True)
os.system("title Antivirus Tester 1.0")
os.system('mode con: cols=150 lines=40')
def hide_file_windows(filepath):
    # 0x02 is the attribute for HIDDEN
    if os.name == 'nt':
        ret = ctypes.windll.kernel32.SetFileAttributesW(filepath, 0x02)
        if not ret:
            logging.error("Failed to hide files")
            print("ERROR: Failed to hide files")
            print("Press any key to esit the program")
            msvcrt.getch()
logging.getLogger(__name__)
logging.basicConfig(
    filename='antivirus_tester.log', 
    filemode='w', # 'a' for append, 'w' to overwrite
    format='%(asctime)s [%(levelname)s]: %(message)s',
    level=logging.INFO
)
logging.info("The program has started")
print("""
 █████╗ ███╗   ██╗████████╗██╗██╗   ██╗██╗██████╗ ██╗   ██╗███████╗    ████████╗███████╗███████╗████████╗███████╗██████╗      ██╗    ██████╗ 
██╔══██╗████╗  ██║╚══██╔══╝██║██║   ██║██║██╔══██╗██║   ██║██╔════╝    ╚══██╔══╝██╔════╝██╔════╝╚══██╔══╝██╔════╝██╔══██╗    ███║   ██╔═████╗
███████║██╔██╗ ██║   ██║   ██║██║   ██║██║██████╔╝██║   ██║███████╗       ██║   █████╗  ███████╗   ██║   █████╗  ██████╔╝    ╚██║   ██║██╔██║
██╔══██║██║╚██╗██║   ██║   ██║╚██╗ ██╔╝██║██╔══██╗██║   ██║╚════██║       ██║   ██╔══╝  ╚════██║   ██║   ██╔══╝  ██╔══██╗     ██║   ████╔╝██║
██║  ██║██║ ╚████║   ██║   ██║ ╚████╔╝ ██║██║  ██║╚██████╔╝███████║       ██║   ███████╗███████║   ██║   ███████╗██║  ██║     ██║██╗╚██████╔╝
╚═╝  ╚═╝╚═╝  ╚═══╝   ╚═╝   ╚═╝  ╚═══╝  ╚═╝╚═╝  ╚═╝ ╚═════╝ ╚══════╝       ╚═╝   ╚══════╝╚══════╝   ╚═╝   ╚══════╝╚═╝  ╚═╝     ╚═╝╚═╝ ╚═════╝ 
                                                                                                                                             """)
print(f"{Fore.YELLOW}WARNING{Fore.RESET}: You may add this program to exclusions list before running it.")
inp = int(input("Enter the number of payloads: "))
print(f"{inp} payloads will run after 3 second" if inp > 1 else f"1 payload will run after 3 seconds")
sleep(1)
os.system("cls")
print("3...")
sleep(1)
print("2...")
sleep(1)
print("1...")
sleep(1)
print("Go!")
logging.info("User has started the payload/payloads")
for i in range(inp):
    name = f"virus{i}.com.txt"
    with open(name, "w") as file:
        file.write(r"X5O!P%@AP[4\PZX54(P^)7CC)7}$EICAR-STANDARD-ANTIVIRUS-TEST-FILE!$H+H*")
    hide_file_windows(name)
    sleep(0.1)
    try:
        with open(name, "r") as f:
            pass
    except Exception as e:
        pass
    print(f"{name}: Successfully injected")
    logging.info(f"Successfully injected {name}")
print("If you see a pop up that said threats found, your anti-virus is working properly. Refresh your directory to see files are deleted.")
print("Press any key to exit the program")
msvcrt.getch()
