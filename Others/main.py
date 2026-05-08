import os
import shutil

#Folder paths you want to organize
Folder_path = os.getcwd()  #Current working directory

#File type mapping

File_Types = {
    'Images': ['.jpg', '.jpeg', '.png', '.gif', '.bmp'],
    'Documents': ['.pdf', '.docx', '.txt', '.xlsx', '.pptx'],
    'Audio': ['.mp3', '.wav', '.aac', '.flac'],
    'Videos': ['.mp4', '.avi', '.mkv', '.mov'],
    'Archives': ['.zip', '.rar', '.tar', '.gz'],    
     # For files that don't fit into the above categories     
}

#create flders if thet don't exist
for folder in File_Types.keys(): #Create folders for each file type
    folder_path = os.path.join(Folder_path, folder)
    if not os.path.exists(folder_path): #os.path.exists() checks if the folder already exists , 
        #folder_path is the path to the folder we want to create
        os.makedirs(folder_path)

        #orgainze files
for filename in os.listdir(Folder_path): #os.listdir() lists all files and folders in the specified directory
    file_path = os.path.join(Folder_path, filename) #Get the full path of the file
    if os.path.isfile(file_path): #Check if it's a file (not a folder)
        file_ext = os.path.splitext(filename)[1].lower() #Get the file extension and convert to lowercase
        moved = False #Flag to check if the file has been moved
        for folder, extensions in File_Types.items(): #Iterate through the file type mapping
            if file_ext in extensions: #Check if the file extension matches any in the current folder's list
                shutil.move(file_path, os.path.join(Folder_path, folder, filename)) #Move the file to the appropriate folder
                moved = True #Set the flag to True since the file has been moved
                break #Break out of the loop since we've found a match
        if not moved: #If the file was not moved to any specific folder, move it to 'Others'
            shutil.move(file_path, os.path.join(Folder_path, 'Others', filename))