import os
import subprocess

# Create /output directory with sudo if needed
os.makedirs("/output", exist_ok=True)

# Write the exact text to /output/entry.txt
text = "I saw the vacancy sign in your old window on Tuesday and almost wrote: I still keep your spare key in the drawer by the door, and I have not been able to throw it out."
with open("/output/entry.txt", "w") as f:
    f.write(text)