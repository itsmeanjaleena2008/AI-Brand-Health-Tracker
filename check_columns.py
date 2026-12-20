
from pathlib import Path

# Replace this with your actual folder path
folder = Path(
    r"C:\Users\YourName\Documents\Sephora_Datasets"
)

print("Checking folder:", folder)

if folder.exists():

    csv_files = list(folder.glob("*.csv"))

    print("\nCSV files found:", len(csv_files))

    for file in csv_files:
        print("Found:", file.name)

else:
    print("\nERROR: Folder not found!")
    print("Please check the folder path.")



