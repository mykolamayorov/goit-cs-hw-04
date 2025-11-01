import threading
import time
from collections import defaultdict

def search_in_files_thread(files, keywords, results, lock):
    """Worker function for each thread."""
    for file in files:
        try:
            with open(file, 'r', encoding='utf-8') as f:
                text = f.read()
                for word in keywords:
                    if word.lower() in text.lower():
                        with lock:
                            results[word].append(file)
        except Exception as e:
            print(f"[Thread] Помилка при обробці файлу {file}: {e}")

def threaded_search(files, keywords, num_threads=4):
    """Run keyword search using multithreading."""
    results = defaultdict(list)
    lock = threading.Lock()
    threads = []

    chunk_size = len(files) // num_threads + 1
    start_time = time.time()

    for i in range(0, len(files), chunk_size):
        t = threading.Thread(
            target=search_in_files_thread,
            args=(files[i:i + chunk_size], keywords, results, lock)
        )
        t.start()
        threads.append(t)

    for t in threads:
        t.join()

    print(f"⏱ Час виконання (threading): {time.time() - start_time:.4f} c")
    return dict(results)