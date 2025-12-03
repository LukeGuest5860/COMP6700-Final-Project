For this project, I worked through all seven tasks using the AIDev dataset hosted on HuggingFace. 
The dataset is extremely large, and once I loaded the tables and wrote out the required CSV files, several of the outputs ended up being hundreds of megabytes to over a gigabyte in size. 
Because of that, GitHub’s normal file-size limit wouldn’t allow me to push them directly, so I used Git LFS to store all of the larger CSVs.
Anyone who wants to download or inspect the actual files will need to have Git LFS installed, otherwise GitHub will only show the small pointer files.

Each task is implemented in its own Python script. Task 1–4 extract and clean the pull-request, repository, task-type, and commit-details tables.
Task 5 merges those results and flags pull requests that contain security-related keywords. 
Task 6 adds manual validation only for the security-flagged PRs, and Task 7 scans Python files referenced in the commit details using Bandit to determine whether they contain any vulnerabilities. 
All of the CSV outputs that were required by the project instructions are included, just stored through Git LFS because of the size.

There is also a second repository that contains only the files related to Tasks 6 and 7, since the instructions ask for those to be submitted separately.
Both repositories include the code and the CSVs that were produced. Other than handling the size issues, everything else follows directly from the project description, and all tasks are completed.
