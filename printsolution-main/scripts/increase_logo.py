import glob

files = glob.glob('*.html')

for filename in files:
    with open(filename, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Increase the logo size in the main navbar
    content = content.replace('class="h-14 md:h-16 w-auto object-contain', 'class="h-20 md:h-24 w-auto object-contain')
    
    # Increase the logo size in the mobile sidebar
    content = content.replace('class="h-12 w-auto object-contain"', 'class="h-16 w-auto object-contain"')
    
    # Remove the fixed h-20 height from the navbar so the larger logo doesn't get squished or clip out
    content = content.replace('class="flex justify-between items-center h-20"', 'class="flex justify-between items-center py-2"')
    
    with open(filename, 'w', encoding='utf-8') as f:
        f.write(content)
    print(f"Increased logo size in {filename}")
