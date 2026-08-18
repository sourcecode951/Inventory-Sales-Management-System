import os
import shutil
from datetime import datetime

def backup():
    source = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'database', 'inventory.db')
    backup_dir = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'backups')
    os.makedirs(backup_dir, exist_ok=True)
    
    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
    dest = os.path.join(backup_dir, f'inventory_backup_{timestamp}.db')
    
    shutil.copy2(source, dest)
    print(f"✅ Backup saved to: {dest}")

if __name__ == "__main__":
    backup()




