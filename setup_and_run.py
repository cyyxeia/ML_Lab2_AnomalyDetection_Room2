import os
import sys
import subprocess
import venv


VENV_DIR = ".venv"
REQUIREMENTS_FILE = "requirements.txt"
MAIN_SCRIPT = "anomaly_detection.py"

def get_venv_python():
    """Returns the path to the Python executable inside the virtual environment."""
    if sys.platform == "win32":
        return os.path.join(VENV_DIR, "Scripts", "python.exe")
    return os.path.join(VENV_DIR, "bin", "python")

def main():
    venv_python = get_venv_python()


    if not os.path.exists(VENV_DIR):
        print("🛠️ Virtual environment not found. Creating '.venv'...")
        venv.create(VENV_DIR, with_pip=True)
        print("✅ Virtual environment created successfully.")


    if os.path.exists(REQUIREMENTS_FILE):
        print(f"📦 Installing required packages from {REQUIREMENTS_FILE}...")
        subprocess.run([venv_python, "-m", "pip", "install", "-r", REQUIREMENTS_FILE], check=True)
        print("✅ All dependencies installed.")
    else:
        print(f"⚠️ Warning: {REQUIREMENTS_FILE} not found. Skipping auto-installation.")


    print(f"\n🚀 Launching {MAIN_SCRIPT} inside virtual environment...\n" + "="*50 + "\n")
    subprocess.run([venv_python, MAIN_SCRIPT])

if __name__ == "__main__":
    main()