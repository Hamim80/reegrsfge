import glob

files = glob.glob('*.html')

for filename in files:
    with open(filename, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Decrease the logo size in the main navbar slightly more
    content = content.replace('class="h-16 md:h-20 w-auto object-contain', 'class="h-12 md:h-16 w-auto object-contain')
    
    # Decrease the logo size in the mobile sidebar slightly more
    content = content.replace('class="h-14 w-auto object-contain"', 'class="h-10 w-auto object-contain"')
    
    with open(filename, 'w', encoding='utf-8') as f:
        f.write(content)
    print(f"Adjusted logo size in {filename}")
