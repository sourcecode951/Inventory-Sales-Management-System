import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(__file__)))
from services.data_import import DataImporter

def import_all():
    importer = DataImporter()
    results = importer.import_all()
    importer.print_summary(results)

if __name__ == "__main__":
    import_all()