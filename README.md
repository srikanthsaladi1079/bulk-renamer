# 🗒️ Bulk Renamer - Python Utility Script

**Bulk Renamer** is a lightweight Python script that allows you to rename multiple files in a folder by adding prefixes, suffixes and replacing spaces - all through command line. It includes a dry-run mode for previewing changes safely.

No Internet, no dependencies. Just Pure Python.

---

## 📦 Features

- Add Prefix or Suffix to all filenames.
- Replaces spaces in filename with underscores.
- Preview changes with '--dry-run' before renaming.
- Save as log of all renamed files(optional).
- Works offline using Python's standard Library.

---
## 🚀 Usage

1. Clone the repository:
   ```bash
   git clone https://github.com/srikanthsaladi1079/bulk-renamer.git

2. Navigate to project folder
   ```
   cd bulk_renamer

### ⚒️ Basic Command
```bash
python bulk_renamer.py --path ./ your_folder

🔤 Add Prefix
python bulk_renamer.py --path ./ your_folder --prefix "your_prefix"

🔙 Add Suffix
python bulk_renamer.py --path ./ your_folder --suffix "your_suffix"

🔁 Replace Spaces with Underscores
python bulk_renamer.py --path ./ your_folder --replace-spaces

👀 Dry Run Mode (Preview Only)
python bulk_renamer.py --path ./ your_folder "test_" --dry-run

⚙️ Combine Multiple options
python bulk_renamer.py --path ./ your_folder --prefix "your_prefix" --suffix "your_suffix" --replace-spaces

⚠️ Using "--dry-run" just shows preview of files after renaming but doesn't rename actually since we set dry_run =False so it assumes False as long it is used in command else it shall take it as True and renames files without preview

---

## 📂 Log File

When not in dry-run mode, a rename_log_YYYYMMDD_HHMMSS.json file is created in same directory, recording all changes.

---

## 🤓 Example

Before :
|-sample_files/
|-- photo1.jpg
|-- photo2.jpg

Command:
python bulk_renamer.py --path sample_files --prefix "img" --replace-spaces

Result:
|-sample_files/
|-- img_photo1.jpg
|-- img_photo2.jpg

---

## 🧰 Requirements

- 🐍 Python 3.9x 
- No external packages added

---

## 🧑‍💻 Author

Srikanth Saladi
Python Developer
Github : srikanthsaladi1079

---

## 🪪 License

This project is open-source and free to use for any purpose with credits.