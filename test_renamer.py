from batch_renamer_pkg.file_scanner import scan_files
from batch_renamer_pkg.name_generator import generate_new_names
from batch_renamer_pkg.renamer import rename_files
import os

test_dir = "/tmp/test_rename"
os.makedirs(test_dir,exist_ok=True)

for i in range(1,4):
    with open(f"{test_dir}/photo{i}.jpg","w") as f:
        f.write("dummy content")

print("Test Files created: ")
for f in os.listdir(test_dir):
    print(f" {f}")

files = scan_files(test_dir)
print(f"\nScanned {len(files)} files")

new_names = generate_new_names(files,"Chut")
print(f"Generated new names: {new_names}")

print("\n--- DRY RUN (preview only) ---")
results = rename_files(files, new_names, dry_run=True)


print("\n--- ACTUAL RENAME ---")
results = rename_files(files, new_names, dry_run=False)

print("\nFinal files in directory:")
for f in os.listdir(test_dir):
    print(f"  {f}")