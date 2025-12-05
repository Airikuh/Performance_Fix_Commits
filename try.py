from pydriller import Repository
from pydriller import git
import csv
import subprocess
import os
import re




# First Clone the Repositories to Your Specified Computer Location
def clone_repositories(input_file):
    # Read the Lines from the VR Project List Text File
    with open(input_file, 'r') as file:
        repositories = file.readlines()
        # Iterate Through Each of the Repositories 
    for repository in repositories:
        try:
            # Strip the Leading Trails
            repository_URL = repository.strip()
            name = repository_URL.split('/')[-1].replace('.git', '')
            # If the Repository is Not Already Cloned to the Specified Computer Location, Clone it!
            if not os.path.exists(name):
                git.Repo.clone_from(repository_URL, name)
                # If the Respository was Successfully Cloned, Display to Screen
            print(f"Success Clone of {name}")
            # If The Repository Couldn't Be Cloned, Display Reason (issue) to Screen 
        except Exception as issue:
            print(f"The Cloning of {repository} Failed Due to {issue}")




# Next Search for the Performance Bug Fix Keywords
def Search_Keywords(repository_Name):
    # Performance Keywords to search in commit message specified by Task 2 
    keywords = ["performance", "speed up", "accelerate", "fast", "slow", "latency", "contention", "optimize", "efficient"]
    # Create a list of Performance fixes that will be written into the csv file
    performance_fixes = []
    print(f"Repository: {repository_Name}")
    # Try to look through the repository
    try:
        # Traverse the commits in the Repository
        for commit in Repository(repository_Name).traverse_commits():
            # Commit.msg cannot be Changed! It is Git Specific.
            print(commit.msg)	
            commit_message = commit.msg.lower()
            # Loop Through the Performance Keywords and Append to list of Performance Fixes. 
            for keyword in keywords:
                if re.search(r'\b' + re.escape(keyword) + r'\b', commit_message):
                    print(f"commitMessage: {commit.msg} Keyword: {keyword}")
                    performance_fixes.append({'repository_Name': repository_Name, 'message': commit.msg,'commit_id': commit.hash})
                    break
    # If Path or Processing Error Occur, Print to Screen to Let User Know
    except Exception as issue:
        print(f"Path Error Found for: {repository_Name}: {issue}")
    except Exception as issue:
        print(f"Processing Error for: {repository_Name}: {issue}")       
        # Return the List of Performance Bug Fixes Found 
    return performance_fixes	        







# Third Write to CSV File
def write_to_CSV_File(performance_fixes, output_file):
    # Open the CSV File we are Going to Write to
    with open(output_file, 'w', newline='') as CSV_File:
        # Label the Headers with the Specified Titles in Task 3
        columns = ['Project Repo Name', 'Performance Fix Commit Message', 'Commit id']
        # Write the Headers to the CSV FIle
        write_to_File = csv.DictWriter(CSV_File, fieldnames = columns)
        write_to_File.writeheader()
        # Loop Through Performance Bug Fixes, and Write the Information Pulled from the Search to the CSV File
        for fix in performance_fixes:
            write_to_File.writerow({
                'Project Repo Name': fix['repository_Name'],
                'Performance Fix Commit Message': fix['message'],
                'Commit id': fix['commit_id']})









def main():
    #Get the VR Project List Text File with the Repository's information
    input_file = 'C:/Users/airik/OneDrive/Desktop/cis/VR_Project_List.txt'
    # Create the CSV File to write to with the Performance Fix Commits
    output_file = 'C:/Users/airik/OneDrive/Desktop/cis/performance_fix_commits.csv'
    # Clone the Repositories
    clone_repositories(input_file)
    # Create a List to Hold all the Performance Bug Fixes
    list_Performance_Fixes = []
    # While the VR Project List File is Open, Read Each Line
    with open(input_file, 'r') as file:
        repositories = file.readlines()
    # Iterate through the Repostories 1 at a time
    # This Code is a Repeat of the clone_repositories Function
    for repository in repositories:
        # Remove Leading Trails of String
        repository_URL = repository.strip()
        # If the Repository URL is Successfully Found, Call the Function to Search for the Specific Bug Keywords
        if repository_URL:  
            name = os.path.basename(repository_URL).replace('.git', '')
            commit_Keywords = Search_Keywords(name)
            # If Commit Keywords are successful found, Add to Performance Fix List.
            if commit_Keywords:
            	list_Performance_Fixes.extend(commit_Keywords)         
    print(len(list_Performance_Fixes))	
# Write the Performance Bug Fixes to the CSV File
    write_to_CSV_File(list_Performance_Fixes, output_file)






if __name__ == "__main__":
    main()








