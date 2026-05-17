import glob

files = glob.glob('*.html')

for filename in files:
    with open(filename, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Replace the logo image source
    content = content.replace('src="Untitled-1.png"', 'src="logo.png"')
    
    # Also replace the favicon if they want the favicon updated to the new logo
    content = content.replace('href="Untitled-1.png"', 'href="logo.png"')
    
    with open(filename, 'w', encoding='utf-8') as f:
        f.write(content)
    print(f"Updated to logo.png in {filename}")
