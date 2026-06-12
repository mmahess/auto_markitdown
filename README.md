# Auto-MarkItDown (Drag-and-Drop)

A lightweight, zero-UI, drag-and-drop batch document-to-Markdown converter for Windows, powered by **Microsoft MarkItDown**. 

No complex command-line prompts, no heavy UIs—just drag, drop, and convert.

---

## Features
- **Zero-UI Drag-and-Drop**: Convert files instantly by dragging and dropping them directly onto `convert.bat` (or a shortcut to it on your Desktop).
- **Batch Processing**: Select and drop multiple documents at once to convert them sequentially.
- **Dedicated Output Directory**: Automatically saves all converted markdown (`.md`) files in an `output/` folder.
- **Smart Duplicate Prevention**: Automatically appends ` (1)`, ` (2)`, etc., to filenames if a file with the same name already exists in the output folder.
- **Automatic Setup & Updates**: 
  - Creates its own local Python virtual environment (`.venv`) on the first run.
  - Automatically updates dependencies if you modify `requirements.txt`.
- **Windows UTF-8 Optimized**: Native support for UTF-8 streams prevents terminal encoding errors (like crash on checkmarks/crosses) in the Windows command prompt.

---

## Supported Formats
- **PDF** (`.pdf`)
- **Word** (`.docx`)
- **Excel** (`.xlsx`)
- **PowerPoint** (`.pptx`)
- **Web & Text** (`.html`, `.txt`, etc.)

---

## How to Set Up
1. **Clone the repository** (or download the files) to any folder on your computer:
   ```bash
   git clone https://github.com/yourusername/auto_markitdown.git
   cd auto_markitdown
   ```
2. **Make sure Python is installed** and added to your system environment variables (`PATH`).
3. That's it! The batch file will set up the virtual environment (`.venv`) and download necessary packages (like `markitdown[pdf]` and `colorama`) automatically during your first conversion.

---

## How to Use
1. Select one or more documents (PDFs, Word files, HTML, etc.).
2. Drag and drop them directly onto **`convert.bat`**.
3. A command-line window will open showing the progress:
   - **On Success**: Shows a summary and auto-closes in 3 seconds.
   - **On Failure**: Displays the error message and waits for you to press any key to close (so you can inspect what went wrong).
4. Find your converted Markdown files in the `output/` directory!

> [!TIP]
> **Desktop Shortcut Hook**: Right-click `convert.bat` -> `Send to` -> `Desktop (create shortcut)`. You can now drag and drop files onto that desktop shortcut from anywhere on your PC!

---

## Project Structure
- **`convert.bat`**: The entrypoint batch script that handles venv creation, package installation, environment activation, and file forwarding.
- **`convert.py`**: The core Python script containing file handling, duplicate check renaming, terminal formatting, and conversion orchestration.
- **`requirements.txt`**: List of dependencies (`markitdown[pdf]` and `colorama`).
- **`output/`**: (Auto-created) The destination folder for all converted `.md` files.
