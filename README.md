\# Log Analyzer



\## What it does



This script reads a sample log file and counts failed login attempts by IP address. It prints a warning for any IP that has 5 or more failures.



\## How to run it



1\. Open a terminal in this folder.

2\. Run:

&#x20;  ```

&#x20;  python analyzer.py

&#x20;  ```



\## What I learned



I learned how to read a file line by line, use a dictionary to count things, and filter results based on a threshold. I also practiced fixing indentation errors and making sure filenames have the right extensions.



\## Limitations



The script counts all failures equally, no matter how far apart they are in time. Five failures over a whole month would be flagged the same as five failures in ten seconds.



Built with some coaching from an AI assistant (Claude). 

