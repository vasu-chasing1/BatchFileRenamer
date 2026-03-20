import os 


def generate_new_names(files,prefix):

    new_names = []
    counter = 1
    
    for file in files:
      

        filename = os.path.basename(file)

        name,ext = os.path.splitext(filename)
        
        new_filename = f"{prefix}_{counter}{ext}"
        new_names.append(new_filename)
        counter +=1

    return new_names
