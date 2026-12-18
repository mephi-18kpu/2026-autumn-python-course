from pathlib import Path

script_directory = Path(__file__).resolve().parent
file_path = Path(__file__)

print(__name__)
print(file_path.stem)
print(script_directory)
