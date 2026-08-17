import os
from datetime import datetime

class Logger:
    def __init__(self, log_file='app.log'):
        self.log_file = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'logs', log_file)
        os.makedirs(os.path.dirname(self.log_file), exist_ok=True)
    
    def log(self, message, level='INFO'):
        timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        with open(self.log_file, 'a', encoding='utf-8') as f:
            f.write(f"[{timestamp}] [{level}] {message}\n")
    
    def info(self, message):
        self.log(message, 'INFO')
    
    def warning(self, message):
        self.log(message, 'WARNING')
    
    def error(self, message):
        self.log(message, 'ERROR')