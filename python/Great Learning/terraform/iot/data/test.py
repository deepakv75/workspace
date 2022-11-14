import sys
import time

def print_progress_bar(index, total, label):
    n_bar = 50  # Progress bar width
    progress = index / total
    sys.stdout.write('\r')
    sys.stdout.write(f"[{'=' * int(n_bar * progress):{n_bar}s}] {int(100 * progress)}%  {label}")
    sys.stdout.flush()

print_progress_bar(2,100,'uploading')
time.sleep(2)
print_progress_bar(1000,10000,'uploading')
time.sleep(2)
print_progress_bar(5000,10000,"half way")
