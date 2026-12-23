SkillBaaz chalane ka tarika (Python install hona chahiye)
1. Zip kholo, skillbaaz folder mein terminal/cmd kholo
2. pip install -r requirements.txt
3. Admin password set karo (apna lamba password likho)
   Windows cmd:  set ADMIN_PASSWORD=yahan_password
   PowerShell:   $env:ADMIN_PASSWORD="yahan_password"
   Mac/Linux:    export ADMIN_PASSWORD=yahan_password
4. python app.py
5. Browser: http://localhost:5000   Admin: http://localhost:5000/admin/login
Backup: python backup.py
Hosting par SECRET_KEY aur ADMIN_PASSWORD dono set karo. [ ] wali jagah bharo.
