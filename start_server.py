"""Start the blog extractor web server (auto-installs dependencies)."""
import subprocess
import sys

# Install dependencies if missing
subprocess.check_call([sys.executable, "-m", "pip", "install", "-e", "."], cwd=r"C:\Users\chand\Downloads\Blog-Extractor")

# Start the app
from blog_extractor.app import main
main()
