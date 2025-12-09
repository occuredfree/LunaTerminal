Luna Terminal

Luna is my first project that I decided to publish. It was developed on a phone since I didn't have a computer at hand. The project took about 7 hours to create.

Description

Luna is a prototype terminal with numerous simulations of real Linux functions. The project is written in Python and provides basic commands for navigating a virtual file system, working with sudo privileges, and retrieving system information.

Main Features

· Virtual file system with directories /home/, /etc/, /bin/, /root/, /
· Sudo privilege system with password setup capability
· fetch command to detect the operating system
· Error code system (Error 1.0–4.0)
· Screen clearing (clear)
· Interactive help for commands

How to Use

1. Run the file LunaTerminal.py
2. At the main menu, type command to get a list of available commands
3. Use cd Run to enter file system navigation mode
4. To access root directories, set a sudo password with the sudoers command

Available Commands

Main Commands:

· command — show all commands
· clear — clear the screen
· exit — exit the terminal
· fetch — show platform information
· INF — show error code descriptions
· sudoers — configure sudo password

Navigation Commands:

· cd Run — launch the file system navigator
· cd --info — information about the cd command
· ls — show files in the current directory
· sudo ls — show files with root privileges

Commands in Navigation Mode:

· cd /directory/ — switch to the specified directory
· ls — show files in the directory
· sudo ls — show files with root privileges
· exit — return to the main terminal
· sudoers — set sudo password

File System

Directories and Their Contents:

· /home/ — homecfg, hyprcfg, usercfg, kernel
· /etc/ — ghostkernel, fastfetch, bin.py, sudoers
· /bin/ — accessible only via sudo ls: linux, linux-headers, fstab
· /root/ — libcfg, glib, grubcfg, grub
· / — accessible only via sudo ls: 0x1cfg, assemblycfg, python3.2.1, main.py

Error Codes

· Error 1.0 — invalid command
· Error 2.0 — invalid format
· Error 3.0 — cannot open directory / invalid directory name format
· Error 4.0 — sudo password not set

Technical Details

· Language: Python 3
· Version: 0.3
· Requirements: Python 3.x, OS with ANSI escape code support (for colored output)
· Developed on: Mobile device (phone
