import os 


def rename_files(files, new_names, dry_run = False):
     
     """
    Rename files with new names.
    
    Args:
        files (list): List of old file paths
        new_names (list): List of new filenames
        dry_run (bool): If True, show what would happen. If False, actually rename.
    
    Returns:
        dict: Status of each rename
    """
    
     results = {}

     for old_path,new_name in zip(files, new_names):
          # Get directory of old file
          directory = os.path.dirname(old_path)
          new_path = os.path.join(directory,new_name)

          if dry_run:
               print(f"Would rename: {old_path} -> {new_name}")

          else:
               try:
                    os.rename(old_path,new_path)
                    print(f"Renamed: {old_path}->{new_name}")
                    results[old_path]= "Success"

               except Exception as e:
                    print(f"Error renaming {old_path} - {e}")
                    results[old_path]=f"Failed: {e}"


     return results




