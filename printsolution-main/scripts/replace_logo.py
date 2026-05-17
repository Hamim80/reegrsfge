import re
import glob

files = glob.glob('*.html')

# The block to replace
old_logo_regex = re.compile(r'<!-- Logo -->.*?<div class="flex items-center space-x-2">\s*<div class="w-10 h-10 bg-gradient-to-br from-blue-600 to-blue-700 rounded-lg flex items-center justify-center">\s*<svg.*?</svg>\s*</div>\s*<div>\s*<span class="text-2xl font-bold text-blue-900">print</span><span class="text-2xl font-bold text-orange-500">solution</span>\s*<p class="text-\[10px\] text-gray-500 uppercase font-bold tracking-widest">Premium Quality Printing</p>\s*</div>\s*</div>', re.DOTALL)

# The block to replace in mobile sidebar
old_mobile_logo_regex = re.compile(r'<div class="flex items-center space-x-2">\s*<span class="text-2xl font-bold text-blue-900">প্রিন্ট</span><span class="text-2xl font-bold text-orange-500">সলিউশন</span>\s*</div>', re.DOTALL)

# New logo HTML
new_logo_html = '''<!-- Logo -->
                <a href="index.html" class="flex items-center">
                    <img src="Untitled-1.png" alt="Print Solution Logo" class="h-14 md:h-16 w-auto object-contain hover:scale-105 transition-transform duration-300">
                </a>'''

new_mobile_logo_html = '''<div class="flex items-center">
                    <img src="Untitled-1.png" alt="Print Solution Logo" class="h-12 w-auto object-contain">
                </div>'''

for filename in files:
    with open(filename, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Replace main nav logo
    content = old_logo_regex.sub(new_logo_html, content)
    
    # Replace mobile menu logo
    content = old_mobile_logo_regex.sub(new_mobile_logo_html, content)
    
    with open(filename, 'w', encoding='utf-8') as f:
        f.write(content)
    print(f"Updated logo in {filename}")

