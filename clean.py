import os
import shutil

print("--- STARTING CLEANUP ---")
found = False
# Walk through all folders to find the hidden .egg-info directories
for root, dirs, files in os.walk("."):
    for d in dirs:
        if d.endswith(".egg-info"):
            path = os.path.join(root, d)
            print(f"FOUND: {path}")
            try:
                shutil.rmtree(path)
                print(f"  -> DELETED Successfully")
                found = True
            except Exception as e:
                print(f"  -> ERROR deleting: {e}")

if not found:
    print("No .egg-info folders were found. The directory is clean.")
else:
    print("--- CLEANUP COMPLETE ---")