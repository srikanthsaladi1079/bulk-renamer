# A simply utility script to bulk rename files in a given folder. Supports adding prefix or suffix, replacing spaces, and dry-run preview mode.
#Import required Libraries          
import os
import argparse
import json 
from datetime import datetime

#Defining  main function
#folder : path to folder containing our files, prefix : string to add at start of filename 
#suffix : string to add at end of filename, dry_run : if True, it only shows what would happen(a preview)
#replace_spaces : replace spaces with "_", log : whether to save a .json log file of changes
def rename_file(folder, prefix="", suffix="", dry_run=False, replace_spaces=False, log=True):
    #Check if file exists in given folder 
    if not os.path.isdir(folder):
        print(f"Error: {folder} is not a valid folder/ not found")
        return 
    #Create a list for log files which shows changes        
    renamed_log = []
    files = os.listdir(folder)
    
    #Loop through all files in the folder
    for filename in files:
        old_path = os.path.join(folder, filename)
        if not os.path.isfile(old_path):
            continue # Skip subfolders or non-file entries
        
        #using splittext filename gets split ex: image.jpg into name = "image", ext = ".jpg" 
        name, ext = os.path.splitext(filename)
        if replace_spaces:
            name = name.replace(" ", "_")
        #builds new name = prefix + name + suffix + extension
        new_name = f"{prefix}{name}{suffix}{ext}"
        #new path is folder where we shall save our renamed files,renamed files are saved in new_name 
        new_path = os.path.join(folder, new_name)
        
        #Dry Run for preview
        if dry_run:
            print(f"[DRY-RUN] Would rename: {filename} --> {new_name}")
        else:
            os.rename(old_path, new_path)
            renamed_log.append({"old" : filename, "new" : new_name})
            print(f"Renamed: {filename} --> {new_name}")
    
    if log and not dry_run and renamed_log:
        log_file = f"rename_log_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
        with open(log_file, "w") as f:
            json.dump(renamed_log, f, indent=2)
            print("Log file saved to {log_file}")
            
#Main function 
def main():
    #parse command line arguments
    parser = argparse.ArgumentParser(description="Bulk rename files in a directory")
    parser.add_argument("--path", required=True, help="Target folder path")
    parser.add_argument("--prefix", default="", help="Prefix to add to file name")
    parser.add_argument("--suffix", default="", help="Suffix to add to filename")
    parser.add_argument("--replace-spaces", action="store_true", help="Replace spaces with underscores")
    parser.add_argument("--dry-run", action="store_true", help="Preview changes without renaming")
    args = parser.parse_args()
    rename_file(args.path, args.prefix, args.suffix, args.dry_run, args.replace_spaces)
    
if __name__ == "__main__":
    main()
    

