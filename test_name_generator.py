from batch_renamer_pkg.name_generator import generate_new_names

files = [
    "/home/user/photo1.jpg",
    "/home/user/photo2.jpg",
    "/home/user/photo3.jpg"
]
prefix = "Family"

new_names = generate_new_names(files,prefix)

print("Original Files: ")
for f in files:
    print(f" {f}")

print("\nNew names: ")
for new in new_names:
    print(f" {new}")
    