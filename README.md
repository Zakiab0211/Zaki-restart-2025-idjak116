# Zaki-restart-2025-idjak116
 ___        ______     ____ _                 _  ___  
/ \ \      / / ___|   / ___| | ___  _   _  __| |/ _ \ 
___        ______     ____ _                 _  ___  
/ \ \      / / ___|   / ___| | ___  _   _  __| |/ _ \ 
/ _ \ \ /\ / /___ \ | | | |/ _ | | | |/ ` | () |
/ ___ \ V V / ) | | || | () | || | (| |_, |
// __/_/ |/ _||___/ _,|_,| //

yaml
Copy code

Hi there! Welcome to AWS Cloud9!  

To get started, create some files, play with the terminal, or visit [AWS Cloud9 Docs](https://docs.aws.amazon.com/console/cloud9/).  

Happy coding! 🚀

---

## 📌 Description
Kode latihan Python untuk kelas **IDJAK118**

---

## 🔗 How to integrate AWS Cloud9 with GitHub (SSH Method)

1. **Generate SSH key & register ke GitHub**
   ```bash
   mkdir -p ~/.ssh
   ssh-keygen -t ed25519 -C "your_email@example.com" -f ~/.ssh/github
   eval "$(ssh-agent -s)"
   ssh-add ~/.ssh/github
   cat ~/.ssh/github.pub

2.Tambahkan ke GitHub → Settings > SSH and GPG Keys.

Validasi koneksi

ssh git@github.com

3. Tambahkan .gitignore

.ssh/
.c9/

4.Init repo & remote
git init
git remote remove origin || true
git remote add origin git@github.com:Zakiab0211/Zaki-restart-2025-idjak116.git
git checkout -B main

5.Sync ke GitHub

git pull origin main --allow-unrelated-histories || true
git add .
git commit -m "first commit"
git push origin main --force

❌ Error yang Pernah Muncul & Solusi

remote origin already exists
→ git remote remove origin

branch 'main' already exists
→ git checkout main

Permission denied (publickey)
→ Generate SSH key baru, add ke GitHub.

Push Protection: secrets detected
→ Tambahkan .ssh/ ke .gitignore lalu hapus dari history:

git rm -r --cached .ssh
pip install git-filter-repo
git filter-repo --path .ssh --invert-paths
git commit -m "Remove SSH keys from history"
git push origin main --force


✅ Sekarang workflow standar:

git add .
git commit -m "Update"
git push origin main


