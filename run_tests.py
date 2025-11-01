import os
import threading_version as th_mod
import multiprocessing_version as mp_mod

def prepare_test_files():
    """Create simple test text files."""
    os.makedirs("texts", exist_ok=True)
    texts = {
        "file1.txt": "Test for Python threading module.",
        "file2.txt": "This is a test for multiprocessing example.",
        "file3.txt": "We use threads and processes for parallel test.",
        "file4.txt": "Simple test for concurrent processing in Python."
    }
    for name, content in texts.items():
        with open(os.path.join("texts", name), "w", encoding="utf-8") as f:
            f.write(content)

def main():
    prepare_test_files()
    folder = "./texts"
    files = [os.path.join(folder, f) for f in os.listdir(folder) if f.endswith(".txt")]
    keywords = ["python", "thread", "process", "test"]

    print("=== Багатопотокова версія ===")
    res1 = th_mod.threaded_search(files, keywords, num_threads=3)
    for k, v in res1.items():
        print(f"{k}: {v}")

    print("\n=== Багатопроцесорна версія ===")
    res2 = mp_mod.multiprocessing_search(files, keywords, num_processes=3)
    for k, v in res2.items():
        print(f"{k}: {v}")

if __name__ == "__main__":
    main()