import re

files = ['services.html', 'corporate-gifts.html']

for filename in files:
    with open(filename, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Add aos delay data sequentially to service cards
    cards = re.split(r'<div class="bg-white border-2 border-gray-50 rounded-2xl p-8 service-card group">', content)
    
    if len(cards) > 1:
        new_content = cards[0]
        delay = 0
        for i in range(1, len(cards)):
            card_html = cards[i]
            
            # replace internal elements for the new card look
            # The structure from old to new:
            # <h4 class="text-xl font-bold mb-3">TITLE</h4>
            # <p class="text-gray-500 mb-6">TEXT</p>
            # <a ...>
            
            card_html = re.sub(r'<h4 class="text-xl font-bold mb-3">(.*?)</h4>', 
                               r'<div class="absolute inset-0 bg-gradient-to-br from-indigo-50 to-transparent opacity-0 group-hover:opacity-100 transition-opacity duration-500"></div>\n                    <div class="relative z-10">\n                        <h4 class="text-2xl font-bold mb-3 text-gray-900 group-hover:text-indigo-600 transition-colors">\1</h4>', 
                               card_html)
            card_html = card_html.replace('<p class="text-gray-500 mb-6">', '<p class="text-gray-600 mb-8 leading-relaxed">')
            
            # Close the relative z-10 div before the end of the card
            # The card ends at the next closing div before the next card or end of grid
            # This regex replaces the link and adds the closing div.
            card_html = re.sub(r'<a (.*?)class="text-blue-600 font-bold flex items-center whatsapp-btn inline-block">অর্ডার দিন <span class="ml-2">→</span></a>',
                               r'<a \1class="text-indigo-600 font-bold flex items-center group/btn inline-block">অর্ডার দিন <span class="ml-2 transform group-hover/btn:translate-x-2 transition-transform">→</span></a>\n                    </div>',
                               card_html)
            
            new_card_start = f'<div class="bg-white border border-gray-100 rounded-3xl p-8 hover:shadow-[0_20px_50px_rgba(8,_112,_184,_0.07)] transition-all duration-500 group relative overflow-hidden" data-aos="fade-up" data-aos-delay="{delay}">'
            new_content += new_card_start + card_html
            delay += 100
        
        with open(filename, 'w', encoding='utf-8') as f:
            f.write(new_content)
        print(f"Updated cards in {filename}")
