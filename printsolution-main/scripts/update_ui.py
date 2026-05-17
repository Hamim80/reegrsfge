import os
import re

html_files = [
    'index.html', 'services.html', 'portfolio.html', 
    'corporate-gifts.html', 'pricing.html', 'team.html'
]

def get_head(title, is_portfolio=False):
    extra_css = ""
    if is_portfolio:
        extra_css = """
        .carousel {
            padding: 20px 0;
            overflow: hidden;
            width: 100%;
        }

        .marquee-track {
            display: flex;
            width: max-content;
            animation: scroll-marquee 60s linear infinite;
        }

        .carousel:hover .marquee-track {
            animation-play-state: paused;
        }

        .logo-container {
            display: flex;
            align-items: center;
            flex-shrink: 0;
        }

        .logo-container img {
            min-height: 200px;
            max-height: 240px;
            margin: 10px 16px;
            border-radius: 12px;
            box-shadow: 0 10px 20px rgba(0,0,0,0.06);
            transition: all 0.4s cubic-bezier(0.4, 0, 0.2, 1);
            cursor: pointer;
            background: linear-gradient(135deg, #f3f4f6 0%, #e5e7eb 100%);
            border: 1px solid rgba(229, 231, 235, 0.5);
            max-width: none;
            flex-shrink: 0;
        }

        .logo-container img:hover {
            transform: translateY(-5px) scale(1.02);
            box-shadow: 0 15px 30px rgba(79, 70, 229, 0.15);
            border-color: rgba(79, 70, 229, 0.3);
        }

        @keyframes scroll-marquee {
            0% { transform: translateX(0); }
            100% { transform: translateX(-50%); }
        }
"""
    return f"""<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{title}</title>
    <link rel="icon" type="image/x-icon" href="logo.png">
    <script src="https://cdn.tailwindcss.com"></script>
    <link href="https://fonts.googleapis.com/css2?family=Hind+Siliguri:wght@400;500;600;700&display=swap" rel="stylesheet">
    <link href="https://unpkg.com/aos@2.3.1/dist/aos.css" rel="stylesheet">
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css">
    <style>
        body {{
            font-family: 'Hind Siliguri', sans-serif;
        }}

        .dropdown:hover .dropdown-menu {{
            display: block;
        }}

        .hero-pattern {{
            background-color: #f8fafc;
            background-image: url("https://www.transparenttextures.com/patterns/cubes.png");
        }}

        .whatsapp-btn {{
            transition: all 0.3s ease;
        }}

        .whatsapp-btn:hover {{
            transform: scale(1.05);
            box-shadow: 0 10px 15px -3px rgb(0 0 0 / 0.2);
        }}

        .service-card {{
            transition: all 0.5s;
        }}
        .service-card:hover {{
            box-shadow: 0 25px 50px -12px rgb(0 0 0 / 0.25);
            transform: translateY(-0.5rem);
        }}

        #mobile-menu {{
            transform: translateX(-100%);
            transition: transform 0.4s ease-in-out;
        }}

        #mobile-menu.active {{
            transform: translateX(0);
        }}
{extra_css}    </style>
</head>"""

def get_nav(active_page):
    def cls(page):
        return "text-indigo-600 font-bold" if page == active_page else "hover:text-indigo-600 transition"

    return f"""    <!-- Top Bar -->
    <div class="bg-gradient-to-r from-blue-900 to-blue-700 text-white text-xs md:text-sm py-1.5 px-4 text-center font-medium">
        ইভেন্ট প্রিন্টিংয়ে বিশেষ ছাড় পেতে আজই যোগাযোগ করুন!
    </div>

    <!-- Navbar -->
    <nav class="bg-white/80 backdrop-blur-md border-b sticky top-0 z-50 shadow-sm transition-all duration-300">
        <div class="max-w-7xl mx-auto px-4">
            <div class="flex justify-between items-center py-2">
                <!-- Logo -->
                <a href="index.html" class="flex items-center">
                    <img src="logo.png" alt="Print Solution Logo"
                        class="h-10 md:h-12 w-auto object-contain hover:scale-105 transition-transform duration-300">
                </a>

                <!-- Desktop Menu -->
                <div class="hidden lg:flex items-center space-x-6 text-sm font-semibold text-gray-700">
                    <a href="index.html" class="{cls('index')}">হোম</a>
                    <a href="services.html" class="{cls('services')}">সার্ভিসসমূহ</a>
                    <a href="corporate-gifts.html" class="{cls('corporate-gifts')}">কর্পোরেট গিফট</a>
                    <a href="pricing.html" class="{cls('pricing')}">প্রাইসিং</a>
                    <a href="team.html" class="{cls('team')}">আমাদের টিম</a>
                    <a href="portfolio.html" class="{cls('portfolio')}">আমাদের কাজ</a>
                    <a href="https://wa.me/8801715738598?text=হ্যালো,%20প্রিন্ট%20সলিউশন%20থেকে%20অর্ডার%20করতে%20চাই"
                        target="_blank"
                        class="bg-blue-600 text-white px-5 py-1.5 rounded-full font-bold whatsapp-btn">অর্ডার করুন</a>
                </div>

                <!-- Mobile Hamburger Button -->
                <button id="menu-btn" class="lg:hidden text-gray-700 focus:outline-none">
                    <svg xmlns="http://www.w3.org/2000/svg" class="w-6 h-6" fill="none" viewBox="0 0 24 24"
                        stroke="currentColor">
                        <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2"
                            d="M4 6h16M4 12h16M4 18h16" />
                    </svg>
                </button>
            </div>
        </div>
    </nav>

    <!-- Mobile Sidebar -->
    <div id="mobile-menu" class="fixed inset-y-0 left-0 z-50 w-64 max-w-[80%] bg-white shadow-2xl lg:hidden">
        <div class="p-5">
            <div class="flex justify-between items-center mb-6">
                <div class="flex items-center">
                    <img src="logo.png" alt="Print Solution Logo" class="h-8 w-auto object-contain">
                </div>
                <button id="close-btn" class="text-gray-500">
                    <svg xmlns="http://www.w3.org/2000/svg" class="w-6 h-6" fill="none" viewBox="0 0 24 24"
                        stroke="currentColor">
                        <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2"
                            d="M6 18L18 6M6 6l12 12" />
                    </svg>
                </button>
            </div>

            <div class="flex flex-col space-y-4 text-base font-medium">
                <a href="index.html" class="{cls('index')}">হোম</a>
                <a href="services.html" class="{cls('services')}">সার্ভিসসমূহ</a>
                <a href="corporate-gifts.html" class="{cls('corporate-gifts')}">কর্পোরেট গিফট</a>
                <a href="pricing.html" class="{cls('pricing')}">প্রাইসিং</a>
                <a href="team.html" class="{cls('team')}">আমাদের টিম</a>
                <a href="portfolio.html" class="{cls('portfolio')}">আমাদের কাজ</a>
                <a href="https://wa.me/8801715738598?text=হ্যালো,%20প্রিন্ট%20সলিউশন%20থেকে%20অর্ডার%20করতে%20চাই"
                    target="_blank"
                    class="bg-blue-600 text-white py-2 px-5 rounded-full text-center font-bold whatsapp-btn mt-4">অর্ডার
                    করুন</a>
            </div>
        </div>
    </div>

    <!-- Backdrop -->
    <div id="backdrop" class="fixed inset-0 bg-black/60 z-40 hidden lg:hidden"></div>"""

footer_and_scripts = """    <!-- Stats Section -->
    <section class="bg-indigo-900 py-12 md:py-16 relative overflow-hidden">
        <div class="absolute inset-0 bg-[url('https://www.transparenttextures.com/patterns/stardust.png')] opacity-30">
        </div>
        <div class="max-w-7xl mx-auto px-4 grid grid-cols-2 md:grid-cols-4 gap-6 text-center relative z-10">
            <div data-aos="zoom-in" data-aos-delay="0">
                <p class="text-3xl md:text-4xl font-extrabold text-amber-400 mb-1 md:mb-2"><span class="counter" data-target="500">0</span>+
                </p>
                <p class="text-indigo-100 font-medium text-sm md:text-base">রেগুলার ক্লায়েন্ট</p>
            </div>
            <div data-aos="zoom-in" data-aos-delay="100">
                <p class="text-3xl md:text-4xl font-extrabold text-amber-400 mb-1 md:mb-2"><span class="counter" data-target="48">0</span>
                    ঘণ্টা</p>
                <p class="text-indigo-100 font-medium text-sm md:text-base">এক্সপ্রেস ডেলিভারি</p>
            </div>
            <div data-aos="zoom-in" data-aos-delay="200">
                <p class="text-3xl md:text-4xl font-extrabold text-amber-400 mb-1 md:mb-2">সেরা মান</p>
                <p class="text-indigo-100 font-medium text-sm md:text-base">আধুনিক মেশিনারি</p>
            </div>
            <div data-aos="zoom-in" data-aos-delay="300">
                <p class="text-3xl md:text-4xl font-extrabold text-amber-400 mb-1 md:mb-2">সুপার সাপোর্ট</p>
                <p class="text-indigo-100 font-medium text-sm md:text-base">সার্বক্ষণিক যোগাযোগ</p>
            </div>
        </div>
    </section>

    <!-- Footer -->
    <footer class="bg-gray-50 pt-12 pb-6 border-t">
        <div class="max-w-7xl mx-auto px-4">
            <div class="grid grid-cols-2 md:grid-cols-4 gap-8 mb-8">
                <div>
                    <h5 class="font-bold text-blue-900 mb-4 uppercase tracking-wider text-sm">সার্ভিসসমূহ</h5>
                    <ul class="text-gray-600 space-y-2 text-sm">
                        <li><a href="services.html" class="hover:text-blue-600">বিজনেস কার্ড</a></li>
                        <li><a href="services.html" class="hover:text-blue-600">আইডি কার্ড প্রিন্ট</a></li>
                        <li><a href="services.html" class="hover:text-blue-600">কাস্টম ডায়েরি</a></li>
                        <li><a href="services.html" class="hover:text-blue-600">মগ ও টি-শার্ট</a></li>
                    </ul>
                </div>
                <div>
                    <h5 class="font-bold text-blue-900 mb-4 uppercase tracking-wider text-sm">কোম্পানি</h5>
                    <ul class="text-gray-600 space-y-2 text-sm">
                        <li><a href="#" class="hover:text-blue-600">আমাদের সম্পর্কে</a></li>
                        <li><a href="#" class="hover:text-blue-600">যোগাযোগ</a></li>
                        <li><a href="portfolio.html" class="hover:text-blue-600">গ্যালারি</a></li>
                    </ul>
                </div>
                <div>
                    <h5 class="font-bold text-blue-900 mb-4 uppercase tracking-wider text-sm">সাহায্য</h5>
                    <ul class="text-gray-600 space-y-2 text-sm">
                        <li><a href="#" class="hover:text-blue-600">কিভাবে অর্ডার করবেন?</a></li>
                        <li><a href="#" class="hover:text-blue-600">পেমেন্ট মেথড</a></li>
                        <li><a href="#" class="hover:text-blue-600">ডেলিভারি পলিসি</a></li>
                    </ul>
                </div>
                <div>
                    <h5 class="font-bold text-blue-900 mb-4 uppercase tracking-wider text-sm">যোগাযোগ</h5>
                    <p class="text-sm text-gray-600 mb-2"><a href="tel:01715738598" class="hover:text-blue-600">📞
                            01715738598</a></p>
                    <p class="text-sm text-gray-600 mb-2"><a href="https://wa.me/8801715738598" target="_blank"
                            class="hover:text-green-600 font-semibold">📱 WhatsApp: 01715738598</a></p>
                    <p class="text-sm text-gray-600 mb-4">📍 ঢাকা, বাংলাদেশ</p>
                    <div class="flex space-x-3">
                        <a href="https://www.facebook.com/printsolutionfb24"
                            class="w-8 h-8 bg-blue-600 rounded-full flex items-center justify-center text-white text-sm"><i class="fa-brands fa-facebook-f"></i></a>
                        <a href="https://www.instagram.com/printsolution.24/"
                            class="w-8 h-8 bg-red-600 rounded-full flex items-center justify-center text-white text-sm"><i class="fa-brands fa-instagram"></i></a>
                    </div>
                </div>
            </div>
            <div class="border-t pt-6 text-center text-xs md:text-sm text-gray-400">
                © ২০২৬ প্রিন্ট সলিউশন ডট কম। সকল স্বত্ব সংরক্ষিত।
            </div>
        </div>
    </footer>

    <!-- JavaScript for Sidebar and Effects -->
    <script src="https://unpkg.com/aos@2.3.1/dist/aos.js"></script>
    <script>
        // AOS Initialization
        AOS.init({
            once: true,
            offset: 50,
            duration: 800,
        });

        // Counter Animation
        const counters = document.querySelectorAll('.counter');
        const speed = 100;

        const startCounters = (entries, observer) => {
            entries.forEach(entry => {
                if (entry.isIntersecting) {
                    const counter = entry.target;
                    const target = +counter.getAttribute('data-target');
                    const updateCount = () => {
                        const count = +counter.innerText;
                        const inc = target / speed;
                        if (count < target) {
                            counter.innerText = Math.ceil(count + inc);
                            setTimeout(updateCount, 15);
                        } else {
                            counter.innerText = target;
                        }
                    };
                    updateCount();
                    observer.unobserve(counter);
                }
            });
        };
        const observer = new IntersectionObserver(startCounters, { threshold: 0.1 });
        counters.forEach(counter => {
            observer.observe(counter);
        });

        const menuBtn = document.getElementById('menu-btn');
        const closeBtn = document.getElementById('close-btn');
        const mobileMenu = document.getElementById('mobile-menu');
        const backdrop = document.getElementById('backdrop');

        menuBtn.addEventListener('click', () => {
            mobileMenu.classList.add('active');
            backdrop.classList.remove('hidden');
            document.body.style.overflow = 'hidden';
        });

        closeBtn.addEventListener('click', () => {
            mobileMenu.classList.remove('active');
            backdrop.classList.add('hidden');
            document.body.style.overflow = 'auto';
        });

        backdrop.addEventListener('click', () => {
            mobileMenu.classList.remove('active');
            backdrop.classList.add('hidden');
            document.body.style.overflow = 'auto';
        });
    </script>
</body>
</html>"""

def extract_main_content(html, filename):
    if filename == 'index.html':
        start_pattern = r'<header class="hero-pattern'
        end_pattern = r'<!-- Stats Section -->'
    elif filename == 'portfolio.html':
        start_pattern = r'<div class="max-w-7xl mx-auto px-6 md:px-10 pt-16 pb-8 text-center md:text-left"'
        end_pattern = r'<!-- Stats Section -->'
    elif filename == 'team.html':
        start_pattern = r'<section class="py-20 bg-gray-50">'
        end_pattern = r'<!-- Stats Section -->'
    else:
        start_pattern = r'<section class="py-20 bg-white">'
        end_pattern = r'<!-- Stats Section -->'

    start_idx = re.search(start_pattern, html).start()
    end_idx = html.find('<!-- Stats Section -->', start_idx)
    
    if end_idx == -1:
        end_idx = html.find('<section class="bg-indigo-900', start_idx)
        if end_idx != -1:
            end_idx = html.rfind('<!--', start_idx, end_idx)
            if end_idx == -1:
                end_idx = html.find('<section class="bg-indigo-900', start_idx)

    poppins = ""
    if filename == 'portfolio.html':
        if 'family=Poppins' in html:
            poppins = '<link href="https://fonts.googleapis.com/css2?family=Poppins:wght@400;500;600;700;800;900&display=swap" rel="stylesheet">\\n'
    
    content = poppins + html[start_idx:end_idx].strip()
    
    # Scale down sizes
    content = content.replace('py-20', 'py-12 md:py-16')
    content = content.replace('py-16', 'py-12')
    content = content.replace('text-4xl md:text-6xl', 'text-3xl md:text-5xl')
    content = content.replace('text-3xl md:text-4xl', 'text-2xl md:text-3xl')
    content = content.replace('text-5xl', 'text-4xl')
    content = content.replace('mb-16', 'mb-10')
    content = content.replace('mb-12', 'mb-8')
    content = content.replace('mb-8', 'mb-6')
    content = content.replace('gap-12', 'gap-8')
    content = content.replace('gap-8', 'gap-6')
    content = content.replace('p-8', 'p-6')
    content = content.replace('text-2xl', 'text-xl md:text-2xl')
    content = content.replace('w-40 h-40', 'w-32 h-32') # Team images
    content = content.replace('text-lg', 'text-base')
    content = content.replace('px-10 py-4', 'px-6 py-3 text-base') # Hero buttons
    content = content.replace('h-[500px]', 'h-[400px]') # Hero image
    content = content.replace('w-12 h-12', 'w-10 h-10') # Portfolio icons
    
    return content

import re

for filename in html_files:
    with open(filename, 'r', encoding='utf-8') as f:
        html = f.read()

    title_match = re.search(r'<title>(.*?)</title>', html)
    title = title_match.group(1) if title_match else 'Print Solution'

    page_name = filename.replace('.html', '')

    new_head = get_head(title, is_portfolio=(filename == 'portfolio.html'))
    new_nav = get_nav(page_name)
    main_content = extract_main_content(html, filename)

    new_html = f"""<!DOCTYPE html>
<html lang="bn" translate="no">
{new_head}
<body class="bg-white text-gray-900">
{new_nav}

    {main_content}

{footer_and_scripts}
"""

    with open(filename, 'w', encoding='utf-8') as f:
        f.write(new_html)
    print(f"Updated {filename}")
