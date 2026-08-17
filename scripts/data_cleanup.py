import sqlite3
import os

def cleanup():
    db_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'database', 'inventory.db')
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    # Remove products with negative stock
    cursor.execute("DELETE FROM products WHERE current_stock < 0")
    print(f"Removed {cursor.rowcount} products with negative stock")
    
    conn.commit()
    conn.close()
    print("Cleanup completed!")

if __name__ == "__main__":
    cleanup()