import time
import subprocess
import sys

class terminal:

    def welcome():
        print("Luna terminal technology")
        print("Luna version 0.3")
        print("Typing 'command' to fetch command-list", '\n')

    def sudocfg():
        subprocess.run(["clear"])
        print("{sudo config 0.1 by fire}")
        print("{Please typing 'command' to help}")
        print("###########################")
        print("Please typing you sudo password!")
        sudoers = input("! > ")
        if sudoers == "command":
            print("1 - Typing your password for sudoers to get admin panel 'ls'")
            print("2 - format sudo password - sudo password = None")

        elif sudoers == "format sudo password":
            print("Formating...")
            time.sleep(0.7)
            sudoers = ""
       

        else:
            print(f'Okay, you sudo password - {sudoers}')
            return sudoers

    def direct(sudo_password=""):
        directory = ['/home/', '/bin/', '/etc/', '/root/', '/']
        print("LunaDirect Version 0.1")
        print("typing 'command' to show command")
        print("typing 'exit' to return to main terminal")
        print('\n')

        while True:
            commd = input(">_$  ")
            print('\n')

            if commd == "exit":
                print("Returning to main terminal...")
                break
            elif commd == "command":

                print("LunaDirect command: ")
                print("1 - cd '/directory/' - swipe to directory")
                print("2 - 'ls' - show files directory")
                print("3 - sudo ls - show directory files for root user")
                print("4 - directory - /home/, /etc/, /bin/, /root/, /")
                print("5 - exit - return to main terminal")
                print("6 - sudoers - set sudo password")
            elif commd == "cd /home/":
                commd = input("/home/ > ")
                if commd == "ls":
                    print("homecfg", "hyprcfg", "usercfg", "kernel")

            elif commd == "sudoers":
                sudo_password = terminal.sudocfg()

            elif commd == "cd /bin/":
                commd = input("/bin/ > ")
                if commd == "ls":
                    print("Error 4.0, Cannot show 'bin' directory!")
                elif commd == "sudo ls":
                    if not sudo_password:
                        print("Please Typing password for sudoers config")
                    else:
                        print("linux", "linux-headers", "fstab")

            elif commd == "cd /etc/":
                commd = input("/etc/ > ")
                if commd == "ls":
                    print("ghostkernel", "fastfetch", "bin.py", "sudoers")

            elif commd == "cd /root/":
                commd = input("/root/ > ")
                if commd == "ls":
                    print("libcfg", "glib", "grubcfg", "grub")

            elif commd == "cd /":
                commd = input("/ > ")
                if commd == "ls":
                    print("Error 4.0, Cannot show directory")
                elif commd == "sudo ls":
                    if not sudo_password:
                        print("Please Typing sudo password for sudoers config")   
                    else:
                        print("0x1cfg", "assemblycfg", "python3.2.1", "main.py")

            else:
                print("Error 3.0, No name format directory, please typing 'command'")


terminal.welcome()
sudo_password = ""

while True:
    command = input("/> $ ")

    if command == "clear":
        subprocess.run(["clear"])
        terminal.welcome()

    elif command == "exit":
        break

    elif command == "command":
        print("Command Luna version 0.3")
        print("1: exit - exit to luna")
        print("2: clear - clear terminal text")
        print("3: cd --info - info cd command")
        print("4: cd Run - switch directory")
        print("5: ls - fetch directory files")
        print("6: fetch - info your device")
        print("7: INF - fetch error number info")
        print("8: sudoers - get sudo password")

    elif command == "cd --info":
        print("cd is universal command for switch you directory - cd /home/ and cd /etc/ and cd /bin/!")
        print("cd version - 0.1")

    elif command == "cd Run":
        terminal.direct(sudo_password)

    elif command == "INF":
        print("Error 1.0 - failure command")
        print("Error 2.0 - failure format")
        print("Error 3.0 - Cannot open directory/No name format directory")
        print("Error 4.0 - Sudo password not exist, please typing '/sudoers/etc/open'")

    elif command == "fetch":
        print(sys.platform)

    elif command == "sudoers":
        sudo_password = terminal.sudocfg()

    else:
        print(f'Error 1.0, failure command {command}')
        print("Please typing 'command' to fetch command-list")
