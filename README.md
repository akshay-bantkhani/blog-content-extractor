# Blog Extractor

Extract complete blog content from Contify blog URLs and convert into clean, structured DOCX documents with images and links preserved.

---

## Getting Started (First Time Setup)

Follow these steps once to set up the tool on your machine.

### Step 1: Check Python is installed

Open **Command Prompt** or **PowerShell** and run:

```bash
python --version
```

You should see `Python 3.10` or higher. If not, download Python from https://www.python.org/downloads/ and install it (make sure to check **"Add Python to PATH"** during installation).

### Step 2: Open the project folder

```bash
cd C:\Users\chand\Downloads\Blog-Extractor
```

### Step 3: Install the tool

```bash
pip install -e .
```

This downloads all required libraries and registers the commands. You only need to do this once.

### Step 4: Start the Web UI

```bash
python start_server.py
```

### Step 5: Open in browser

Go to **http://127.0.0.1:5000** in Chrome/Edge/Firefox.

You're ready to extract blogs.

---

## How to Use

### Web UI (Recommended)

1. Start the server: `python start_server.py`
2. Open **http://127.0.0.1:5000** in your browser
3. Paste one or more blog URLs (one per line) into the text box
4. Optionally check **"Include images"** (slower — downloads each image into the doc)
5. Click **Extract to DOCX**
6. Download individual files, or click **Download All (.zip)** for bulk downloads

### Command Line

```bash
# Single URL
blog-extract https://www.contify.com/resources/blog/best-competitive-intelligence-tools/

# Multiple URLs
blog-extract URL1 URL2 URL3

# From a text file (one URL per line)
blog-extract -f urls.txt

# Custom output folder
blog-extract -o my-docs URL
```

Output files are saved to the `output/` folder by default.

---

## Where Are My Files?

All extracted DOCX files are saved in:

```
Blog-Extractor/output/
```

Open this folder to find your downloaded documents.

---

## Starting the Tool Again (After First Setup)

You don't need to install again. Just:

```bash
cd C:\Users\chand\Downloads\Blog-Extractor
python start_server.py
```

Then open **http://127.0.0.1:5000** in your browser.

---

## Troubleshooting

| Problem | Fix |
|---|---|
| `python` not found | Install Python from python.org, check "Add to PATH" |
| `pip install -e .` fails | Try `python -m pip install -e .` instead |
| Port 5000 already in use | Close the other terminal running the server, or wait a minute and retry |
| Extraction is slow | Uncheck "Include images" for faster extraction |
| Missing module error | Run `pip install -e .` again |

---

## Project Structure

```
Blog-Extractor/
├── blog_extractor/          # Python package
│   ├── __init__.py          # Version + public API
│   ├── config.py            # Constants (headers, selectors, settings)
│   ├── scraper.py           # URL fetching, HTML parsing, image downloading
│   ├── cleaner.py           # HTML cleanup (removes ads, nav, sidebar, etc.)
│   ├── converter.py         # HTML to DOCX conversion engine
│   ├── cli.py               # Command-line interface
│   └── app.py               # Flask web UI
├── start_server.py          # Quick-start script (auto-installs deps)
├── setup.py                 # Package installer
├── requirements.txt         # Python dependencies
├── .gitignore
└── output/                  # Generated DOCX files (gitignored)
```

---

## What Gets Extracted

- Title (H1) and all headings (H2-H4)
- Paragraphs, lists (ordered/unordered), tables
- Bold, italic, and hyperlinks
- Images with alt text captions (when "Include images" is enabled)
- Blockquotes
- Source URL appended at the end

## What Gets Excluded

- Header, footer, navigation, sidebar
- Ads, popups, modals, cookie banners
- Forms, newsletter signups, CTAs
- Related posts, social share buttons
- Table of contents, author bio
