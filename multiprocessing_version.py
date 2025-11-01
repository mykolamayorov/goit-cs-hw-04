import multiprocessing
import time
from collections import defaultdict

def search_in_files_process(files, keywords, queue):
    """Worker function for each process."""
    local_results = {word: [] for word in keywords}
    for file in files:
        try:
            with open(file, 'r', encoding='utf-8') as f:
                text = f.read()
                for word in keywords:
                    if word.lower() in text.lower():
                        local_results[word].append(file)
        except Exception as e:
            print(f"[Process] Помилка при обробці файлу {file}: {e}")

    queue.put(local_results)

def multiprocessing_search(files, keywords, num_processes=4):
    """Run keyword search using multiprocessing."""
    queue = multiprocessing.Queue()
    processes = []
    chunk_size = len(files) // num_processes + 1
    start_time = time.time()

    for i in range(0, len(files), chunk_size):
        p = multiprocessing.Process(
            target=search_in_files_process,
            args=(files[i:i + chunk_size], keywords, queue)
        )
        p.start()
        processes.append(p)

    for p in processes:
        p.join()

    results = defaultdict(list)
    while not queue.empty():
        local_results = queue.get()
        for k, v in local_results.items():
            results[k].extend(v)

    print(f"⏱ Час виконання (multiprocessing): {time.time() - start_time:.4f} c")
    return dict(results)