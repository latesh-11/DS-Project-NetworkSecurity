import os 
from pathlib import Path 
import logging 


logging.basicConfig(level=logging.INFO, format='[%(asctime)s]: %(message)s:')

project_name = "networksecurity"

list_of_files = [
    ".github/workflows/main.yaml",
    f"{project_name}/components/__init__.py",
    f"{project_name}/constants/__init__.py",
    f"{project_name}/entity/artifact_entity.py"
    f"{project_name}/entity/config_entity.py",
    f"{project_name}/exception/exception.py",
    f"{project_name}/logging/logger.py",
    f"{project_name}/pipeline/__init__.py",
    f"{project_name}/utils/__init__.py",
    f"{project_name}/__init__.py",
    f"{project_name}/cloud/__init__.py",
    "Dockerfile",
    "main.py",
    ".env",
    "push_data.py",
    "setup.py"
]

for filepath in list_of_files:
    filepath = Path(filepath)
    filedir,filename = os.path.split(filepath)

    if filedir:
        os.makedirs(filedir,exist_ok=True)
        logging.info(f"creating directory {filedir} for the filename {filename}")

    if (not os.path.exists(filepath)) or (os.path.getsize(filepath)==0):
        with open(filepath, 'w') as f:
            pass
            logging.info(f"create empty file {filepath}")
    else:
        logging.info(f"{filepath} already exists")