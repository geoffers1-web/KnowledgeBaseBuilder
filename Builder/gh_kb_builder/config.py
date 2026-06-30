from pathlib import Path

APP_NAME = "GH Knowledge Base Builder V3"
APP_VERSION = "3.0.0 Runnable Starter"

FOLDER_DESCRIPTIONS = {
    "Index": "Master index documents that link to the whole knowledge base.",
    "PDF Library": "Finished PDF documents for everyday reading, searching, printing, and linking.",
    "Source Documents": "Editable LibreOffice master documents such as .odt files.",
    "Python Scripts": "Python programs, utilities, automation scripts, and code examples.",
    "Python Scripts/Backup": "Python backup scripts and backup-related tools.",
    "Python Scripts/Networking": "Python networking scripts, diagnostics, scanning tools, and examples.",
    "Python Scripts/LibreOffice": "Python scripts for LibreOffice automation and document processing.",
    "Python Scripts/PDF": "Python scripts for PDF conversion, checking, hyperlink maintenance, and PDF utilities.",
    "Python Scripts/Utilities": "General-purpose Python helper scripts.",
    "Bash Scripts": "Linux shell scripts, including setup, backup, cleanup, update, and maintenance scripts.",
    "Projects": "Large individual project folders, each with its own notes, documents, scripts, images, and PDFs.",
    "Images": "Screenshots, icons, diagrams, photos, and graphics used in documentation.",
    "Images/LibreOffice": "LibreOffice screenshots, examples, and diagrams.",
    "Images/Fedora": "Fedora/Linux screenshots and setup images.",
    "Images/Networking": "Network diagrams, router screenshots, and connection examples.",
    "Images/Backup Pro": "Backup Pro screenshots, icons, and workflow diagrams.",
    "Templates": "Reusable LibreOffice templates, checklists, project layouts, and starter documents.",
    "Resources": "External reference material such as manuals, guides, datasheets, and command references.",
    "Downloads": "Temporary holding area for files before sorting them into their final location.",
    "Archive": "Old versions, retired documents, previous scripts, and preserved reference material.",
    "Logs": "Backup logs, error logs, dry-run reports, conversion reports, and generated summaries.",
    "Reports": "Generated reports from Knowledge Base Builder.",
}

STARTER_DOCUMENTS = [
    ("Computer Fixes", "Source Documents/Computer Fixes.odt", "PDF Library/Computer Fixes.pdf"),
    ("Networking", "Source Documents/Networking.odt", "PDF Library/Networking.pdf"),
    ("Linux Commands", "Source Documents/Linux Commands.odt", "PDF Library/Linux Commands.pdf"),
    ("Bash Scripting", "Source Documents/Bash Scripting.odt", "PDF Library/Bash Scripting.pdf"),
    ("Python Programming", "Source Documents/Python Programming.odt", "PDF Library/Python Programming.pdf"),
    ("LibreOffice", "Source Documents/LibreOffice.odt", "PDF Library/LibreOffice.pdf"),
    ("PDF Tools", "Source Documents/PDF Tools.odt", "PDF Library/PDF Tools.pdf"),
    ("Backup Pro", "Source Documents/Backup Pro.odt", "PDF Library/Backup Pro.pdf"),
]
