import os
print("Current directory contents:")
for item in os.listdir('.'):
    print(f"  {item} - {'dir' if os.path.isdir(item) else 'file'}")
