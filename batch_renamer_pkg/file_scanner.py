import os 

def scan_files(directory):

    files = []


    for root,dirs,files_in_folder in os.walk(directory):   ### **root** = Current folder path
        for file in files_in_folder:
            full_path = os.path.join(root,file)

            files.append(full_path)


    return files


