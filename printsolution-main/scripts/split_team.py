import shutil
import re
import glob

# 1. Create team.html from portfolio.html
shutil.copy('portfolio.html', 'team.html')

# 2. Modify team.html
with open('team.html', 'r', encoding='utf-8') as f:
    team_content = f.read()

# Change title
team_content = team_content.replace('<title>আমাদের কাজ | প্রিন্ট সলিউশন</title>', '<title>আমাদের টিম | প্রিন্ট সলিউশন</title>')

# Remove Gallery section
gallery_regex = re.compile(r'<section class="py-20 bg-white relative">.*?আমাদের কাজের গ্যালারি.*?</section>', re.DOTALL)
team_content = gallery_regex.sub('', team_content)

# Update active nav link (we will fix all nav links shortly)
with open('team.html', 'w', encoding='utf-8') as f:
    f.write(team_content)

# 3. Modify portfolio.html
with open('portfolio.html', 'r', encoding='utf-8') as f:
    portfolio_content = f.read()

# Remove Team section
team_regex = re.compile(r'<section class="py-20 bg-gray-50">.*?আমাদের দক্ষ টিম.*?</section>', re.DOTALL)
portfolio_content = team_regex.sub('', portfolio_content)

with open('portfolio.html', 'w', encoding='utf-8') as f:
    f.write(portfolio_content)


# 4. Update Navbars across all HTML files
html_files = glob.glob('*.html')

for filename in html_files:
    if filename == 'index.html.html': # Skip backup if exists
        continue
        
    with open(filename, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Desktop Nav update
    # Find the link to portfolio and insert team before it.
    # Note: the active class might be "text-indigo-600 font-bold" or "hover:text-blue-600 transition" or similar.
    # We will just insert the team link before the portfolio link if it doesn't exist.
    if 'team.html' not in content:
        # Desktop
        content = re.sub(
            r'(<a href="portfolio\.html".*?>আমাদের কাজ</a>)', 
            r'<a href="team.html" class="hover:text-blue-600 transition">আমাদের টিম</a>\n                    \1', 
            content
        )
        
    # We also need to fix active states.
    # Reset all team.html to inactive first
    content = content.replace('<a href="team.html" class="text-indigo-600 font-bold">', '<a href="team.html" class="hover:text-blue-600 transition">')
    
    if filename == 'team.html':
        content = content.replace('<a href="team.html" class="hover:text-blue-600 transition">', '<a href="team.html" class="text-indigo-600 font-bold">')
        content = content.replace('<a href="portfolio.html" class="text-indigo-600 font-bold">', '<a href="portfolio.html" class="hover:text-blue-600 transition">')

    with open(filename, 'w', encoding='utf-8') as f:
        f.write(content)
    print(f"Processed {filename}")
