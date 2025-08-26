import os
import subprocess

print("=== Exercise 1: Using os.system ===")
# Menampilkan isi direktori dengan os.system
os.system("ls")

print("\n=== Exercise 2: Using subprocess.run (ls) ===")
# Menampilkan isi direktori dengan subprocess.run
subprocess.run(["ls"])

print("\n=== Exercise 3: Using subprocess.run with 2 args (ls -l) ===")
# Menampilkan isi direktori dalam format panjang
subprocess.run(["ls", "-l"])

print("\n=== Exercise 4: Using subprocess.run with 3 args (ls -l README.md) ===")
# Menampilkan detail hanya untuk file README.md
subprocess.run(["ls", "-l", "README.md"])

print("\n=== Exercise 5: Retrieving system information (uname -a) ===")
# Menampilkan informasi sistem
command = "uname"
commandArgument = "-a"
print(f'Gathering system information with command: {command} {commandArgument}')
subprocess.run([command, commandArgument])

print("\n=== Exercise 6: Retrieving process information (ps -x) ===")
# Menampilkan proses aktif
command = "ps"
commandArgument = "-x"
print(f'Gathering active process information with command: {command} {commandArgument}')
subprocess.run([command, commandArgument])

print("\n✅ Lab selesai: Semua perintah sudah dijalankan dari Python.")