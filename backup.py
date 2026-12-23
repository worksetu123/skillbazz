import os,shutil,datetime
os.makedirs('backups',exist_ok=True)
n=f"backups/skillbaaz_{datetime.datetime.now():%Y%m%d_%H%M%S}.db"
shutil.copy('skillbaaz.db',n); print('Backup ban gaya:',n)
