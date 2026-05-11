import os
import sys
import time


BASE_DIR = os.getcwd()
HIDE_DIR = os.path.join(BASE_DIR, 'hide')
RECOVER_DIR = os.path.join(BASE_DIR, 'recover')


for folder in [HIDE_DIR, RECOVER_DIR]:
    if not os.path.exists(folder):
        os.makedirs(folder)


R = '\033[1;31m'  
G = '\033[1;32m'  
C = '\033[1;36m'  
W = '\033[0m'     
D = '\033[90m'    

def clear():
    os.system('clear' if os.name == 'posix' else 'cls')

def animate_text(text, speed=0.005):
    for char in text:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(speed)
    print()

def show_banner():
    clear()
    banner = f"""
{R}
██╗   ██╗ ██████╗ ██╗██████╗         ██████╗██████╗ ██╗   ██╗██████╗ ████████╗
██║   ██║██╔═████╗██║██╔══██╗       ██╔════╝██╔══██╗╚██╗ ██╔╝██╔══██╗╚══██╔══╝
██║   ██║██║██╔██║██║██║  ██║       ██║     ██████╔╝ ╚████╔╝ ██████╔╝   ██║   
╚██╗ ██╔╝████╔╝██║██║██║  ██║       ██║     ██╔══██╗  ╚██╔╝  ██╔═══╝    ██║   
 ╚████╔╝ ╚██████╔╝██║██████╔╝       ╚██████╗██║  ██║   ██║   ██║        ██║   
  ╚═══╝   ╚═════╝ ╚═╝╚═════╝         ╚═════╝╚═╝  ╚═╝   ╚═╝   ╚═╝        ╚═╝   
{G}========================================================================
{C}>> AUTHOR & LEAD DEVELOPER       : {W}TS 
{C}>> STORAGE MODE                  : {G}ORGANIZED (AUTO-PATH)
{C}>> SECURITY LEVEL                : {R}CLASSIFIED MAXIMUM
{G}========================================================================{W}
"""
    animate_text(banner)

def hide_file():
    print(f"\n{C}[+] INITIATING ENCRYPTION PROTOCOL...{W}")
    filepath = input(f"{G}[?] Enter target file path: {W}").strip()
    
    if not os.path.exists(filepath):
        print(f"{R}[!] ERROR: TARGET NOT FOUND.{W}")
        return
    
    
    filename = os.path.basename(filepath)
    out_path = os.path.join(HIDE_DIR, filename + "_V01D.txt")
    
    print(f"{D}[*] Encrypting & Routing to 'hide' folder...{W}")
    time.sleep(1)
    
    try:
        with open(filepath, 'rb') as f:
            data = f.read()
        
        binary_string = ''.join(format(byte, '08b') for byte in data)
        
        with open(out_path, 'w') as f:
            f.write(binary_string)
            
        print(f"\n{G}[✓] SUCCESS! FILE SECURED IN: {W}V01D-CRYPT/hide/")
        
        del_choice = input(f"\n{R}[?] Destroy original file? (y/n): {W}")
        if del_choice.lower() == 'y':
            os.remove(filepath)
            print(f"{R}[!] ORIGINAL FILE OBLITERATED.{W}")
            
    except Exception as e:
        print(f"{R}[!] FATAL ERROR: {e}{W}")

def recover_file():
    print(f"\n{C}[+] INITIATING RECOVERY PROTOCOL...{W}")
    
    
    files = [f for f in os.listdir(HIDE_DIR) if f.endswith('_V01D.txt')]
    if not files:
        print(f"{R}[!] NO ENCRYPTED FILES FOUND IN 'hide' FOLDER.{W}")
        return

    print(f"{C}\n--- AVAILABLE FILES IN HIDE FOLDER ---{W}")
    for i, f in enumerate(files):
        print(f"{R}[{i}]{W} {f}")
    
    try:
        idx = int(input(f"\n{G}[?] Select file number to recover: {W}"))
        filename = files[idx]
        filepath = os.path.join(HIDE_DIR, filename)
        
        ext = input(f"{G}[?] Enter original extension (e.g. .jpg, .mp4): {W}").strip()
        if not ext.startswith('.'): ext = '.' + ext
        
        
        out_filename = filename.replace("_V01D.txt", "_TS_RESTORED") + ext
        out_path = os.path.join(RECOVER_DIR, out_filename)
        
        print(f"{D}[*] Decrypting & Routing to 'recover' folder...{W}")
        time.sleep(1)
        
        with open(filepath, 'r') as f:
            binary_string = f.read()
            
        byte_data = bytearray(int(binary_string[i:i+8], 2) for i in range(0, len(binary_string), 8))
        
        with open(out_path, 'wb') as f:
            f.write(byte_data)
            
        print(f"\n{G}[✓] SUCCESS! FILE RESTORED IN: {W}V01D-CRYPT/recover/")
        
    except Exception as e:
        print(f"{R}[!] FATAL ERROR: {e}{W}")

def main():
    show_banner()
    while True:
        print(f"\n{R}{W} HIDE FILE (Saves to /hide)")
        print(f"{R}{W} RECOVER FILE (Saves to /recover)")
        print(f"{R}{W} EXIT SYSTEM")
        
        choice = input(f"\n{G}TS_root@V01D-CRYPT:~# {W}")
        
        if choice == '1':
            hide_file()
        elif choice == '2':
            recover_file()
        elif choice == '3':
            print(f"\n{C}[*] Logging out TS... System offline.{W}\n")
            break
        else:
            print(f"{R}[!] INVALID COMMAND.{W}")

if __name__ == "__main__":
    main()

