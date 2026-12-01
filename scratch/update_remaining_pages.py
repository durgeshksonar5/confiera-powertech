# -*- coding: utf-8 -*-
"""
Script to update the remaining 7 HTML pages with complete SEO tags,
Schema markup, GSC verification, Google Analytics, H1 headings,
and rich content matching 'CONFIERA POWERTECH SOLUTIONS PVT LTD SEO File (1).docx'.
"""
import re
import os

BASE_DIR = r"E:\Durgesh work\confiera-powertech"

def build_head(meta_title, meta_desc, meta_keywords, canonical_url, extra_css=""):
    schema_json = f"""    <!-- Schema Code (LocalBusiness) -->
    <script type="application/ld+json">
    {{
      "@context": "https://schema.org",
      "@type": "LocalBusiness",
      "name": "ConfiEra PowerTech Solutions Pvt Ltd",
      "image": "https://confierapowertech.com/assets/confiera-powertech-full-logo.png",
      "@id": "https://confierapowertech.com/#localbusiness",
      "url": "{canonical_url}",
      "telephone": "+919156171235",
      "address": {{
        "@type": "PostalAddress",
        "streetAddress": "Sadgurukrupa bldg, Gurudatta housing society, Near Kalewadi phata, Rahatni",
        "addressLocality": "Rahatni, Pune",
        "postalCode": "411017",
        "addressCountry": "IN"
      }},
      "geo": {{
        "@type": "GeoCoordinates",
        "latitude": 18.6052045,
        "longitude": 73.7800393
      }},
      "areaServed": [
        "Pune", "Mumbai", "PCMC", "Viman Nagar", "Balewadi", "Chinchwad", "Aundh", "Baner", "Wakad"
      ],
      "openingHoursSpecification": {{
        "@type": "OpeningHoursSpecification",
        "dayOfWeek": [
          "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"
        ],
        "opens": "09:00",
        "closes": "19:00"
      }},
      "sameAs": [
        "https://www.linkedin.com/company/122023959/admin/dashboard/",
        "https://www.instagram.com/confierapowertech/",
        "https://www.facebook.com/profile.php?id=61589742416932",
        "https://www.youtube.com/@ConfiEraPowerTech"
      ]
    }}
    </script>"""

    head_content = f"""<head>
    <meta charset="UTF-8">
    <link rel="shortcut icon" href="assets/confiera-powertech-only-logo.png" type="image/x-icon">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <meta name="google-site-verification" content="qe7cig2px53aKU_KDNvAuEquLdTioA5a8a3h0toDW_Q">
    <title>{meta_title}</title>
    <meta name="description" content="{meta_desc}">
    <meta name="keywords" content="{meta_keywords}">
    <meta name="robots" content="index, follow">
    <link rel="canonical" href="{canonical_url}">

    <!-- Open Graph / Facebook -->
    <meta property="og:type" content="website">
    <meta property="og:url" content="{canonical_url}">
    <meta property="og:site_name" content="ConfiEra PowerTech Solutions Pvt Ltd">
    <meta property="og:title" content="{meta_title}">
    <meta property="og:description" content="{meta_desc}">
    <meta property="og:image" content="https://confierapowertech.com/assets/confiera-powertech-full-logo.png">
    <meta property="og:locale" content="en_IN">

    <!-- Twitter -->
    <meta name="twitter:card" content="summary_large_image">
    <meta name="twitter:title" content="{meta_title}">
    <meta name="twitter:description" content="{meta_desc}">
    <meta name="twitter:image" content="https://confierapowertech.com/assets/confiera-powertech-full-logo.png">

    <!-- Google Fonts -->
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:ital,wght@0,200..800;1,200..800&display=swap" rel="stylesheet">
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/remixicon/3.6.0/remixicon.css">

    <!-- Stylesheets -->
    <link rel="stylesheet" href="assets/css/bootstrap.min.css">
    <link rel="stylesheet" href="assets/css/magnific-popup.css">
    <link rel="stylesheet" href="assets/css/slick.css">
    <link rel="stylesheet" href="assets/css/style.css">
    <link rel="stylesheet" href="assets/css/media.css">{extra_css}

    <!-- Google tag (gtag.js) -->
    <script async src="https://www.googletagmanager.com/gtag/js?id=G-4VQZPR2SEB"></script>
    <script>
      window.dataLayer = window.dataLayer || [];
      function gtag(){{dataLayer.push(arguments);}}
      gtag('js', new Date());
      gtag('config', 'G-4VQZPR2SEB');
    </script>

{schema_json}
</head>"""
    return head_content


def update_service_commercial():
    path = os.path.join(BASE_DIR, "service-commercial.html")
    txt = open(path, "r", encoding="utf-8").read()

    new_head = build_head(
        meta_title="Commercial Solar Power Plant in Pune | ConfiEra PowerTech Solutions",
        meta_desc="Set up a commercial solar power plant in Pune for offices, malls, hospitals and schools. Lower operating costs with dependable installation.",
        meta_keywords="commercial solar power plant Pune, commercial solar installation Pune, solar for offices, solar for hospitals and schools, commercial rooftop solar, commercial solar EPC Pune",
        canonical_url="https://confierapowertech.com/service-commercial.html"
    )
    txt = re.sub(r"<head>.*?</head>", new_head, txt, flags=re.DOTALL)

    # Hero section update
    old_hero = r'''<div class="services-home-hero desck-about">\s*<div class="title-of-hero">\s*<p>Commercial Solar Solutions</p>\s*<span><a href="index.html">Home</a> - <a href="service.html">Services</a> - Commercial Solar</span>\s*</div>\s*</div>'''
    new_hero = '''<div class="services-home-hero desck-about">
                <div class="title-of-hero">
                    <h1 style="font-size: 38px; font-weight: 800; line-height: 48px; color: #FFF; margin: 0 0 8px;">Commercial Solar Power Plant in Pune</h1>
                    <span><a href="index.html">Home</a> - <a href="service.html">Services</a> - Commercial Solar Power Plant Pune</span>
                </div>
            </div>'''
    txt = re.sub(old_hero, new_hero, txt)

    # Content H1 to H2 and alt text
    txt = txt.replace(
        '<img src="assets/images/services/image-2.png" alt="Commercial Solar Power Plants">',
        '<img src="assets/images/services/image-2.png" alt="Commercial building with rooftop solar power plant in Pune - ConfiEra PowerTech Solutions">'
    )
    txt = txt.replace(
        '<h1 class="service-heading">Commercial Solar Systems for <span>Offices, IT Parks & Retail</span></h1>',
        '<h2 class="service-heading">Commercial Solar Power Plant in Pune | <span>Offices, IT Parks & Retail</span></h2>'
    )
    txt = txt.replace(
        '<p class="service-subheading">Cut peak daytime tariff rates, hedge against future utility tariff hikes, and achieve ESG sustainability goals with high-output commercial solar EPC.</p>',
        '<p class="service-subheading">Set up a commercial solar power plant in Pune for offices, malls, hospitals, hotels, and schools. ConfiEra PowerTech Solutions delivers high-output commercial rooftop solar and carport installations across Pune, Mumbai, PCMC, Viman Nagar, Balewadi, Chinchwad, Aundh, Baner, and Wakad to lower operating costs with dependable EPC engineering.</p>'
    )

    open(path, "w", encoding="utf-8").write(txt)
    print("Updated service-commercial.html")


def update_service_industrial():
    path = os.path.join(BASE_DIR, "service-industrial.html")
    txt = open(path, "r", encoding="utf-8").read()

    new_head = build_head(
        meta_title="Industrial Solar Installation & Rooftop Solar in Pune | ConfiEra",
        meta_desc="Industrial solar installation in Pune for factories, warehouses and MIDC units. Cut power costs with a system built for your load and roof.",
        meta_keywords="industrial solar installation Pune, industrial rooftop solar Pune, solar for factories Pune, industrial solar company Pune, MIDC solar installation, solar for warehouses, solar for factory roof, tin shed solar installation, GI structure solar",
        canonical_url="https://confierapowertech.com/service-industrial.html"
    )
    txt = re.sub(r"<head>.*?</head>", new_head, txt, flags=re.DOTALL)

    # Hero section update
    old_hero = r'''<div class="services-home-hero desck-about">\s*<div class="title-of-hero">\s*<p>Industrial Solar Solutions</p>\s*<span><a href="index.html">Home</a> - <a href="service.html">Services</a> - Industrial Solar</span>\s*</div>\s*</div>'''
    new_hero = '''<div class="services-home-hero desck-about">
                <div class="title-of-hero">
                    <h1 style="font-size: 38px; font-weight: 800; line-height: 48px; color: #FFF; margin: 0 0 8px;">Industrial Solar Installation in Pune</h1>
                    <span><a href="index.html">Home</a> - <a href="service.html">Services</a> - Industrial Rooftop Solar Pune</span>
                </div>
            </div>'''
    txt = re.sub(old_hero, new_hero, txt)

    # Content H1 to H2 and alt text
    txt = txt.replace(
        '<img src="assets/IMG_20241028_150445.jpg" alt="Industrial Megawatt Scale Solar Power Plants">',
        '<img src="assets/IMG_20241028_150445.jpg" alt="Industrial solar panels installed on a factory building in Pune - ConfiEra PowerTech">'
    )
    txt = txt.replace(
        '<h1 class="service-heading">Industrial Solar EPC for <span>Manufacturing Plants & Sheds</span></h1>',
        '<h2 class="service-heading">Industrial Solar Installation in Pune | <span>Factories, Warehouses & MIDC Units</span></h2>'
    )
    txt = txt.replace(
        '<p class="service-subheading">Power heavy continuous factory loads, maximize power factor stability, and insulate your industrial bottom line from surging high-tension (HT) grid power costs.</p>',
        '<p class="service-subheading">ConfiEra PowerTech Solutions delivers professional industrial solar installation and industrial rooftop solar in Pune for factories, manufacturing facilities, warehouses, and processing plants across Bhosari MIDC, Chakan MIDC, Talegaon, Ranjangaon, Hinjawadi, PCMC, Pune, and Mumbai. We engineer robust GI structure tin shed mounting, HT synchronization, and power-factor optimized solar solutions.</p>'
    )

    open(path, "w", encoding="utf-8").write(txt)
    print("Updated service-industrial.html")


def update_service_ground_mounted():
    path = os.path.join(BASE_DIR, "service-ground-mounted.html")
    txt = open(path, "r", encoding="utf-8").read()

    new_head = build_head(
        meta_title="Industrial Solar Power Plant in Pune | Ground-Mounted Solar | ConfiEra",
        meta_desc="Large-scale industrial solar power plants in Pune, from design to commissioning. Reduce grid dependence and stabilise energy costs. Request a feasibility study.",
        meta_keywords="industrial solar power plant Pune, captive solar power plant, large solar plant Maharashtra, MW scale solar plant, industrial solar EPC, ground mounted solar Pune",
        canonical_url="https://confierapowertech.com/service-ground-mounted.html"
    )
    txt = re.sub(r"<head>.*?</head>", new_head, txt, flags=re.DOTALL)

    # Hero section update
    old_hero = r'''<div class="services-home-hero desck-about">\s*<div class="title-of-hero">\s*<p>Ground-Mounted Solar Solutions</p>\s*<span><a href="index.html">Home</a> - <a href="service.html">Services</a> - Ground-Mounted Solar</span>\s*</div>\s*</div>'''
    new_hero = '''<div class="services-home-hero desck-about">
                <div class="title-of-hero">
                    <h1 style="font-size: 38px; font-weight: 800; line-height: 48px; color: #FFF; margin: 0 0 8px;">Industrial Solar Power Plant in Pune</h1>
                    <span><a href="index.html">Home</a> - <a href="service.html">Services</a> - Ground-Mounted Solar Plant Pune</span>
                </div>
            </div>'''
    txt = re.sub(old_hero, new_hero, txt)

    # Content H1 to H2 and alt text
    txt = txt.replace(
        '<img src="assets/imagess/DJI_0047.JPG" alt="Utility Ground Mounted Solar Farms">',
        '<img src="assets/imagess/DJI_0047.JPG" alt="Large industrial solar power plant with rows of panels in Pune - ConfiEra PowerTech">'
    )
    txt = txt.replace(
        '<h1 class="service-heading">Utility & Captive <span>Ground-Mounted Solar Power Plants</span></h1>',
        '<h2 class="service-heading">Industrial Solar Power Plant in Pune | <span>Captive & Ground-Mounted Solar Farms</span></h2>'
    )
    txt = txt.replace(
        '<p class="service-subheading">Harness vast unutilized land acreage for high-yield captive open access power or utility-scale power export with end-to-end EPC execution.</p>',
        '<p class="service-subheading">ConfiEra PowerTech Solutions offers large-scale industrial solar power plant solutions in Pune and across Maharashtra to serve heavy industries, production centers, and utility-scale open-access power off-takers. From geotechnical land surveys and piling to central inverters and HT transmission line evacuation, reduce grid dependence and stabilize energy costs with our turnkey EPC expertise.</p>'
    )

    open(path, "w", encoding="utf-8").write(txt)
    print("Updated service-ground-mounted.html")


def update_service_institutional():
    path = os.path.join(BASE_DIR, "service-institutional.html")
    txt = open(path, "r", encoding="utf-8").read()

    new_head = build_head(
        meta_title="Institutional Solar Power in Pune | Schools, Colleges & Hospitals | ConfiEra",
        meta_desc="Comprehensive solar power systems for schools, colleges, universities, and hospitals in Pune. Turnkey EPC, net metering, and zero-carbon campus solutions.",
        meta_keywords="institutional solar power Pune, solar for schools Pune, solar for colleges Pune, solar for hospitals Pune, institutional solar EPC Pune, educational campus solar Pune",
        canonical_url="https://confierapowertech.com/service-institutional.html"
    )
    txt = re.sub(r"<head>.*?</head>", new_head, txt, flags=re.DOTALL)

    # Hero section update
    old_hero = r'''<div class="services-home-hero desck-about">\s*<div class="title-of-hero">\s*<p>Institutional Solar Solutions</p>\s*<span><a href="index.html">Home</a> - <a href="service.html">Services</a> - Institutional Solar</span>\s*</div>\s*</div>'''
    new_hero = '''<div class="services-home-hero desck-about">
                <div class="title-of-hero">
                    <h1 style="font-size: 38px; font-weight: 800; line-height: 48px; color: #FFF; margin: 0 0 8px;">Institutional Solar Power in Pune</h1>
                    <span><a href="index.html">Home</a> - <a href="service.html">Services</a> - Institutional Solar Power Pune</span>
                </div>
            </div>'''
    txt = re.sub(old_hero, new_hero, txt)

    # Content H1 to H2 and alt text
    txt = txt.replace(
        '<img src="assets/images/services/image-4.png" alt="Institutional Solar Power Solutions">',
        '<img src="assets/images/services/image-4.png" alt="Solar power system installed on institutional educational campus building in Pune - ConfiEra PowerTech">'
    )
    txt = txt.replace(
        '<h1 class="service-heading">Solar Power for <span>Schools, Universities & Hospitals</span></h1>',
        '<h2 class="service-heading">Institutional Solar Power Systems in Pune | <span>Schools, Colleges & Healthcare</span></h2>'
    )
    txt = txt.replace(
        '<p class="service-subheading">Transform educational and healthcare campuses into zero-carbon learning environments while redirecting energy utility budgets toward student facilities.</p>',
        '<p class="service-subheading">ConfiEra PowerTech Solutions engineers and deploys comprehensive institutional solar power systems in Pune for schools, engineering colleges, universities, and multi-specialty hospitals across Pune, PCMC, Viman Nagar, Balewadi, Chinchwad, Aundh, Baner, and Wakad. Combine daytime power reliability, net metering, and clean energy education for future generations.</p>'
    )

    open(path, "w", encoding="utf-8").write(txt)
    print("Updated service-institutional.html")


def update_service_om_amc():
    path = os.path.join(BASE_DIR, "service-om-amc.html")
    txt = open(path, "r", encoding="utf-8").read()

    new_head = build_head(
        meta_title="Solar O&M and AMC Services in Pune | Plant Maintenance | ConfiEra",
        meta_desc="Professional solar operations, maintenance (O&M) and AMC services in Pune. Inverter diagnostics, module cleaning, testing, thermal imaging, and peak plant uptime.",
        meta_keywords="solar O&M Pune, solar AMC services Pune, solar plant maintenance Pune, solar panel cleaning Pune, inverter servicing Pune, solar testing commissioning Pune",
        canonical_url="https://confierapowertech.com/service-om-amc.html"
    )
    txt = re.sub(r"<head>.*?</head>", new_head, txt, flags=re.DOTALL)

    # Hero section update
    old_hero = r'''<div class="services-home-hero desck-about">\s*<div class="title-of-hero">\s*<p>Solar O&M / AMC Solutions</p>\s*<span><a href="index.html">Home</a> - <a href="service.html">Services</a> - Solar O&M / AMC</span>\s*</div>\s*</div>'''
    new_hero = '''<div class="services-home-hero desck-about">
                <div class="title-of-hero">
                    <h1 style="font-size: 38px; font-weight: 800; line-height: 48px; color: #FFF; margin: 0 0 8px;">Solar Operations, Maintenance (O&M) & AMC in Pune</h1>
                    <span><a href="index.html">Home</a> - <a href="service.html">Services</a> - Solar O&M and AMC Pune</span>
                </div>
            </div>'''
    txt = re.sub(old_hero, new_hero, txt)

    # Content H1 to H2 and alt text
    txt = txt.replace(
        '<img src="assets/imagess/dji_fly_20261001_134426_0146_1790865715201_photo.JPG" alt="Solar Plant Operations and Maintenance AMC Services">',
        '<img src="assets/imagess/dji_fly_20261001_134426_0146_1790865715201_photo.JPG" alt="Solar plant operations maintenance and AMC technician inspecting solar panels in Pune - ConfiEra PowerTech">'
    )
    txt = txt.replace(
        '<h1 class="service-heading">Solar Operations, Maintenance (O&M) & <span>AMC Services</span></h1>',
        '<h2 class="service-heading">Solar Operations, Maintenance (O&M) & <span>Plant AMC in Pune</span></h2>'
    )
    txt = txt.replace(
        '<p class="service-subheading">Protect your solar asset, safeguard 25-year generation warranties, and maximize daily kilowatt-hour yields with data-driven predictive maintenance.</p>',
        '<p class="service-subheading">ConfiEra PowerTech Solutions provides end-to-end solar operations, maintenance (O&M), and annual maintenance contracts (AMC) in Pune, PCMC, Mumbai, and Maharashtra. With drone thermography, regular robotic module cleaning, string inverter troubleshooting, and performance ratio (PR) guarantees, we keep residential, commercial, and industrial solar plants operating at 99%+ uptime.</p>'
    )

    open(path, "w", encoding="utf-8").write(txt)
    print("Updated service-om-amc.html")


def update_projects():
    path = os.path.join(BASE_DIR, "projects.html")
    txt = open(path, "r", encoding="utf-8").read()

    new_head = build_head(
        meta_title="Solar Projects in Pune & Maharashtra | 700+ Installations | ConfiEra",
        meta_desc="Explore our portfolio of 700+ successful rooftop and ground-mounted solar installations delivering 17 MW capacity across Pune, Mumbai, PCMC and Maharashtra.",
        meta_keywords="solar projects Pune, solar installations Maharashtra, industrial solar portfolio Pune, rooftop solar projects PCMC, solar EPC track record Maharashtra",
        canonical_url="https://confierapowertech.com/projects.html"
    )
    txt = re.sub(r"<head>.*?</head>", new_head, txt, flags=re.DOTALL)

    # Hero section update
    old_hero = r'''<div class="services-home-hero desck-about">\s*<div class="title-of-hero">\s*<p>Projects</p>\s*<span><a href="index.html">Home</a> - Projects</span>\s*</div>\s*</div>'''
    new_hero = '''<div class="services-home-hero desck-about">
                <div class="title-of-hero">
                    <h1 style="font-size: 38px; font-weight: 800; line-height: 48px; color: #FFF; margin: 0 0 8px;">Solar Projects Portfolio in Pune & Maharashtra</h1>
                    <span><a href="index.html">Home</a> - Solar Projects Portfolio</span>
                </div>
            </div>'''
    txt = re.sub(old_hero, new_hero, txt)

    # Update portfolio headings & descriptions
    txt = txt.replace(
        '<h2 class="title-about">\n                            Portfolio of <span>Solar Success</span>\n                        </h2>',
        '<h2 class="title-about">\n                            Portfolio of <span>Solar Success (700+ Projects, 17 MW Executed)</span>\n                        </h2>'
    )
    txt = txt.replace(
        '<p class="success-desc">Aerial Drone Survey | Ground-Mounted Solar EPC Plant Execution & Commissioning across Maharashtra.</p>',
        '<p class="success-desc">Aerial Drone Survey | MW-Scale Ground-Mounted Industrial Solar Power Plant EPC Execution & Commissioning across Pune, PCMC, and Maharashtra.</p>'
    )
    txt = txt.replace(
        '<p class="success-desc">Custom Elevated Heavy-Duty Structural Rooftop Solar Installation maximizing terrace usability.</p>',
        '<p class="success-desc">Custom Elevated Heavy-Duty Structural Rooftop Solar Installation in Pune & PCMC, maximizing usable terrace space while generating clean solar power.</p>'
    )

    open(path, "w", encoding="utf-8").write(txt)
    print("Updated projects.html")


def update_contact():
    path = os.path.join(BASE_DIR, "contact.html")
    txt = open(path, "r", encoding="utf-8").read()

    new_head = build_head(
        meta_title="Contact Solar EPC Experts in Pune | ConfiEra PowerTech Solutions",
        meta_desc="Get in touch with ConfiEra PowerTech Solutions Pvt Ltd in Rahatni, Pune. Call +91 9156171235 for free site survey, solar feasibility study, and consultation.",
        meta_keywords="contact solar company Pune, solar EPC Pune address, solar consultation Pune, ConfiEra PowerTech phone number, solar installation Rahatni Pune, solar company contact Maharashtra",
        canonical_url="https://confierapowertech.com/contact.html",
        extra_css='\n    <link rel="stylesheet" href="assets/css/solar-calculator.css">'
    )
    txt = re.sub(r"<head>.*?</head>", new_head, txt, flags=re.DOTALL)

    # Hero section update
    old_hero = r'''<div class="services-home-hero desck-about">\s*<div class="title-of-hero">\s*<p>Contact Us</p>\s*<span><a href="index.html">Home</a> - Contact Us</span>\s*</div>\s*</div>'''
    new_hero = '''<div class="services-home-hero desck-about">
                <div class="title-of-hero">
                    <h1 style="font-size: 38px; font-weight: 800; line-height: 48px; color: #FFF; margin: 0 0 8px;">Contact ConfiEra PowerTech Solutions in Pune</h1>
                    <span><a href="index.html">Home</a> - Contact Us</span>
                </div>
            </div>'''
    txt = re.sub(old_hero, new_hero, txt)

    # Update contact headings & text
    txt = txt.replace(
        '<p class="contatc-title">Get In Touch With ConfiEra</p>',
        '<h2 class="contatc-title" style="font-size: 26px; font-weight: 700; color: #151515; margin-bottom: 12px;">Contact Solar EPC Experts in Pune</h2>'
    )
    txt = txt.replace(
        '<p class="contact-desc">We exist to eliminate confusion in power decisions by delivering the perfect-fit solar solution for your home, commercial complex, or industrial plant.</p>',
        '<p class="contact-desc">We exist to eliminate confusion in power decisions by delivering the perfect-fit solar solution for your home, housing society, commercial facility, or industrial plant across Pune, Mumbai, PCMC, Viman Nagar, Balewadi, Chinchwad, Aundh, Baner, and Wakad.</p>'
    )
    txt = txt.replace(
        '<img src="assets/imagess/DSC00003.JPG" alt="ConfiEra Solar Office">',
        '<img src="assets/imagess/DSC00003.JPG" alt="Contact ConfiEra PowerTech Solutions solar EPC office in Rahatni Pune">'
    )

    open(path, "w", encoding="utf-8").write(txt)
    print("Updated contact.html")


if __name__ == '__main__':
    update_service_commercial()
    update_service_industrial()
    update_service_ground_mounted()
    update_service_institutional()
    update_service_om_amc()
    update_projects()
    update_contact()
    print("ALL REMAINING 7 PAGES UPDATED SUCCESSFULLY!")
