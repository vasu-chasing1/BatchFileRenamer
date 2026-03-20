from batch_renamer_pkg.file_scanner import scan_files
from batch_renamer_pkg.name_generator import generate_new_names
from batch_renamer_pkg.renamer import rename_files
import logging

def main():

    """
    Main CLI entry point for Batch File Renamer
    """
    logging.basicConfig(level=logging.INFO, format='%(message)s')
    logging.getLogger('batch_renamer_pkg.renamer').setLevel(logging.INFO)
    logging.info("--- Welcome to Batch File Renamer ---")

    directory = input("Enter yours Working directory: ")
    prefix = input("Enter prefix: ")

    dry_run_input = input("Dry run? (y/n): ").lower()
    
    if dry_run_input == "y":
        dry_run = True

    else:
        dry_run = False

    files = scan_files(directory) 
    new_names = generate_new_names(files,prefix)
    results = rename_files(files,new_names,dry_run)
    logging.info("✅ Batch Renaming Complete!")


if __name__ == "__main__":
    main()
    


