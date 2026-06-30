# GH Knowledge Base Builder V3 Runnable Starter

This version is runnable.

## Run from the top-level folder

```bash
./Start_Knowledge_Base.sh
```

If needed, first run:

```bash
chmod +x Start_Knowledge_Base.sh
```

## Run from the Builder folder

```bash
cd Builder
python3 main.py
```

## Requirements on Fedora

```bash
sudo dnf install python3 python3-tkinter libreoffice
```

## What this version does

- Opens a working desktop GUI
- Detects the Knowledge Base folder
- Creates the portable folder structure
- Creates README files
- Creates a Master Index text file
- Creates a LibreOffice-friendly temporary HTML index
- Uses LibreOffice headless to create Master Index.odt and Master Index.pdf
- Checks links in the Master Index
- Opens the Knowledge Base folder, ODT index, PDF index, and reports folder

This is a runnable V3 foundation, not yet the final full production application.
