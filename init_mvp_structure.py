import os

BASE_DIR = os.getcwd()

folders = [
    "app",
    "scripts"
]

files = {
    "app": [
        "main.py",
        "config.py",
        "db.py",
        "llm.py",
        "call_flow.py",
        "twilio_handlers.py",
        "models.py",
    ],
    "scripts": [
        "dialer.py",
    ],
    "": [
        ".env.example",
        "requirements.txt",
        "README.md",
    ]
}

def create_structure():
    print("📁 Initializing MVP folder structure...\n")

    # Create folders
    for folder in folders:
        path = os.path.join(BASE_DIR, folder)
        if not os.path.exists(path):
            os.makedirs(path)
            print(f"✅ Created folder: {folder}")
        else:
            print(f"⚠️ Folder already exists: {folder}")

    # Create files
    for folder, file_list in files.items():
        for file in file_list:
            file_path = os.path.join(BASE_DIR, folder, file)
            if not os.path.exists(file_path):
                with open(file_path, "w", encoding="utf-8") as f:
                    f.write("")
                print(f"📄 Created file: {file_path}")
            else:
                print(f"⚠️ File already exists: {file_path}")

    print("\n🚀 MVP structure setup complete.")

if __name__ == "__main__":
    create_structure()
