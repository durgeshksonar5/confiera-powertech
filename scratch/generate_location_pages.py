# -*- coding: utf-8 -*-
"""
Generates 9 SEO-optimized Location Landing Pages in /locations/
using the exact index.html visual design, sections, styles, and scripts,
with differentiated, authentic content sourced from CONFIERA POWERTECH SOLUTIONS PVT LTD SEO File (1).docx.
Also updates sitemap.xml with all 9 new location URLs without modifying any existing HTML/CSS/JS pages.
"""

import json
import os
import re

BASE_DIR = r"E:\Durgesh work\confiera-powertech"
LOCATIONS_DIR = os.path.join(BASE_DIR, "locations")
os.makedirs(LOCATIONS_DIR, exist_ok=True)

LOCATIONS = [
    {
        "slug": "pune",
        "name": "Pune",
        "region": "Pune, Maharashtra",
        "calc_city": "Pune",
        "meta_title": "Solar EPC Company & Installation in Pune | ConfiEra PowerTech Solutions",
        "meta_desc": "Trusted solar EPC company and solar panel installation in Pune for homes, housing societies, offices, and industrial facilities. Site survey, engineering & net metering.",
        "meta_keywords": "solar EPC company in Pune, solar panel installation in Pune, rooftop solar Pune, residential solar installation Pune, commercial solar power plant Pune, industrial solar installation Pune, hybrid solar system Pune, solar subsidy installation Pune",
        "hero_badge": "Confidence in Every Unit of Power | Solar EPC in Pune",
        "hero_h1": "Solar EPC Company & Solar Installation in <span>Pune</span>",
        "hero_desc": "ConfiEra PowerTech Solutions Pvt Ltd, headquartered in Rahatni, Pune, delivers complete turnkey Solar EPC, rooftop solar, hybrid systems, and industrial solar power plants across Pune & Maharashtra — backed by 10+ years experience, 700+ executed projects, and 17 MW capacity.",
        "hero_alt": "Solar EPC team installing rooftop solar panels in Pune",
        "services_badge": "Solar Services in Pune",
        "services_h2": "Turnkey Solar Solutions for <span>Every Sector in Pune</span>",
        "services_desc": "From independent bungalows and housing societies to corporate offices, educational campuses, and factories across Pune, we design and install Solar PV systems tailored to your exact electrical load and roof conditions.",
        "service_cards": [
            {
                "title": "Residential & Society Solar in Pune",
                "desc": "Custom rooftop solar and hybrid systems with battery backup for Pune homes, villas, and housing societies, with guidance on PM Surya Ghar central subsidy and net metering.",
                "alt": "House with rooftop solar panels installed in Pune",
                "href": "../service-residential.html"
            },
            {
                "title": "Commercial Solar Power Plant Pune",
                "desc": "Grid-tied commercial solar PV systems engineered for Pune offices, malls, hospitals, hotels, and schools to cut daytime operating electricity costs.",
                "alt": "Commercial building with rooftop solar power plant in Pune",
                "href": "../service-commercial.html"
            },
            {
                "title": "Industrial Solar Installation Pune",
                "desc": "High-capacity industrial rooftop solar, tin shed GI structures, and captive solar power plants engineered for manufacturing plants and warehouses in and around Pune.",
                "alt": "Industrial solar panels installed on a factory building in Pune",
                "href": "../service-industrial.html"
            }
        ],
        "about_badge": "About ConfiEra PowerTech — Pune HQ",
        "about_h2": "Your Trusted Solar EPC Partner in <span class=\"about-title-accent\">Pune, Maharashtra</span>",
        "about_lead": "Based in Rahatni, Pune, <strong>ConfiEra PowerTech Solutions Pvt Ltd</strong> specializes in engineering, procurement, and construction (EPC) for Solar PV systems. With <strong>10+ years</strong> of experience, <strong>700+ installations</strong>, and <strong>17 MW</strong> capacity, we eliminate confusion in solar decisions.",
        "about_sub": "A reliable solar installation in Pune depends on proper roof orientation assessment, shadow analysis, structural safety, electrical integration, and DISCOM net metering coordination. We handle every stage under one roof — from feasibility study to testing, commissioning, and O&M.",
        "about_alt": "Solar PV panel array installed in Pune by ConfiEra PowerTech Solutions Pvt Ltd",
        "consult_h2": "Book a Free <span>Solar Site Survey in Pune</span>",
        "consult_desc": "Schedule an on-site rooftop or industrial assessment in Pune with our engineering team to review your electricity bills, structural conditions, and customized Solar PV sizing.",
        "why_h2": "Engineering Solar Across Pune. <span>Delivering Confidence.</span>",
        "why_desc": "Pune receives strong sunlight through much of the year, making rooftop and industrial solar practical for residential, commercial, and industrial properties. We engineer the right-sized system rather than a one-size-fits-all kit.",
        "process_h2": "Our Solar EPC Process in <span>Pune</span>",
        "faq_h2": "Pune Solar EPC & Installation <span>FAQs</span>",
        "faqs": [
            {
                "q": "What does turnkey Solar EPC in Pune include?",
                "a": "Solar EPC covers Engineering, Procurement, and Construction under one roof. Our Pune engineering team handles site evaluation, shadow and structural assessment, system sizing, equipment procurement, panel mounting, electrical integration, testing, commissioning, and ongoing O&M support."
            },
            {
                "q": "Can Pune homeowners apply for PM Surya Ghar solar subsidy?",
                "a": "Eligible residential rooftop solar customers in Pune may qualify for central financial assistance (up to ₹78,000 under PM Surya Ghar norms, depending on system capacity and official scheme guidelines). We guide homeowners through application steps, approved components, and net metering documentation."
            },
            {
                "q": "How do you determine the right solar system size for a Pune property?",
                "a": "Rather than filling every square foot of roof space blindly, we analyze your actual electricity consumption, connected load, tariff category, roof orientation, shading, and structural condition before recommending the optimal kWp capacity."
            },
            {
                "q": "Do you install solar for commercial offices, hospitals, and schools in Pune?",
                "a": "Yes. We engineer commercial solar power plants across Pune for office buildings, retail malls, hotels, hospitals, educational institutions, and warehouses, synchronizing generation with peak daytime HVAC, lighting, and equipment loads."
            },
            {
                "q": "Do you offer hybrid solar systems with battery backup in Pune?",
                "a": "Yes. Our hybrid solar systems integrate Solar PV modules, hybrid inverters, battery storage, and grid connectivity so homes and businesses in Pune can generate clean daytime power while keeping critical loads backed up during grid outages."
            },
            {
                "q": "Where is ConfiEra PowerTech located in Pune for consultations?",
                "a": "Our Pune office is located at Sadgurukrupa Bldg, Gurudatta Housing Society, Near Kalewadi Phata, Rahatni, Pune - 411017. You can visit us or call +91 9156171235 to arrange a site survey anywhere in Pune."
            }
        ]
    },
    {
        "slug": "mumbai",
        "name": "Mumbai",
        "region": "Mumbai, Maharashtra",
        "calc_city": "Mumbai",
        "meta_title": "Solar EPC & Rooftop Solar Installation in Mumbai | ConfiEra PowerTech",
        "meta_desc": "Commercial solar power plants, housing society rooftop solar, and hybrid solar installations in Mumbai. Engineered turnkey Solar EPC across Mumbai by ConfiEra PowerTech.",
        "meta_keywords": "solar installation Mumbai, commercial solar power plant Mumbai, rooftop solar Mumbai, housing society solar Mumbai, industrial solar Mumbai, solar EPC company Mumbai, hybrid solar system Mumbai",
        "hero_badge": "Confidence in Every Unit of Power | Serving Mumbai",
        "hero_h1": "Commercial & Rooftop Solar Installation in <span>Mumbai</span>",
        "hero_desc": "ConfiEra PowerTech Solutions Pvt Ltd extends full-scope Solar EPC engineering across Mumbai — helping housing societies, commercial offices, hospitals, hotels, and warehouses maximize limited urban terrace space with safe, high-yield Solar PV systems.",
        "hero_alt": "Commercial building with rooftop solar power plant serving Mumbai clients",
        "services_badge": "Solar Solutions for Mumbai",
        "services_h2": "Engineered Solar PV Systems for <span>Mumbai Properties</span>",
        "services_desc": "Mumbai's high-rise housing societies, commercial towers, logistics warehouses, and healthcare institutions require precision structural mounting, careful cable routing, and efficient layouts to maximize power output on compact rooftops.",
        "service_cards": [
            {
                "title": "Housing Society & Home Solar Mumbai",
                "desc": "On-grid and hybrid rooftop solar installations tailored for Mumbai cooperative housing societies and independent residences to reduce common meter and domestic bills.",
                "alt": "Rooftop solar installation for Mumbai housing societies and residences",
                "href": "../service-residential.html"
            },
            {
                "title": "Commercial Solar Power Plant Mumbai",
                "desc": "High-efficiency rooftop Solar PV systems for Mumbai corporate offices, retail spaces, hotels, hospitals, and educational campuses with heavy daytime cooling and lift loads.",
                "alt": "Commercial rooftop solar plant for Mumbai office and retail buildings",
                "href": "../service-commercial.html"
            },
            {
                "title": "Warehouse & Industrial Solar Mumbai",
                "desc": "Structurally audited GI mounting structures and industrial rooftop solar plants for warehouses, cold storages, and processing facilities across the Mumbai region.",
                "alt": "Industrial solar panels mounted on warehouse shed roof serving Mumbai",
                "href": "../service-industrial.html"
            }
        ],
        "about_badge": "Serving Mumbai From Our Maharashtra HQ",
        "about_h2": "Trusted Solar EPC Engineering Serving <span class=\"about-title-accent\">Mumbai Businesses & Societies</span>",
        "about_lead": "Headquartered in Rahatni, Pune with <strong>10+ years</strong> of EPC experience, <strong>700+ executed projects</strong>, and <strong>17 MW</strong> commissioned capacity, <strong>ConfiEra PowerTech Solutions Pvt Ltd</strong> serves commercial, industrial, and residential clients across Mumbai.",
        "about_sub": "Mumbai projects demand strict attention to coastal wind conditions, parapet shading on high-rise terraces, existing electrical infrastructure, and waterproofing integrity. Our engineers design every array for long-term durability, safe grounding, and dependable net metering integration.",
        "about_alt": "ConfiEra PowerTech commercial solar PV execution for Mumbai",
        "consult_h2": "Request a Free <span>Solar Consultation for Mumbai</span>",
        "consult_desc": "Share your Mumbai building's roof type, monthly electricity usage, and load requirements with our Pune-based engineering specialists to schedule a technical evaluation.",
        "why_h2": "Precision Solar Engineering for <span>Mumbai</span>",
        "why_desc": "From 50 kWp commercial systems in Mumbai to multi-hundred kW industrial plants across Maharashtra, we deliver engineered layouts, compliant safety protection, and dependable commissioning.",
        "process_h2": "Our Project Delivery Process for <span>Mumbai</span>",
        "faq_h2": "Mumbai Solar Installation <span>FAQs</span>",
        "faqs": [
            {
                "q": "Can Mumbai housing societies and commercial buildings benefit if rooftop area is limited?",
                "a": "Yes. Urban roofs in Mumbai often share space with overhead tanks or HVAC units. Our engineering team performs detailed layout planning and shadow analysis so you utilize usable shadow-free space safely while leaving clear maintenance walkways."
            },
            {
                "q": "How do you address coastal wind loads and roof waterproofing in Mumbai?",
                "a": "We evaluate roof age, structural condition, and wind factors before selecting mounting hardware. Installations use corrosion-resistant structures, proper anchoring/non-penetrative methods where applicable, and sealed cable routing to protect roof integrity."
            },
            {
                "q": "Does ConfiEra PowerTech handle commercial solar plants for offices, hotels, and hospitals in Mumbai?",
                "a": "Yes. Commercial establishments in Mumbai run heavy daytime loads for lighting, air conditioning, computers, and elevators. We design commercial Solar PV capacities calibrated to daytime consumption patterns and electrical infrastructure."
            },
            {
                "q": "Where is ConfiEra PowerTech's office located, and how do you execute Mumbai projects?",
                "a": "Our registered office is in Rahatni, Pune (411017), and our project engineering, procurement, and commissioning teams actively serve Mumbai and Maharashtra — including executed 50 kWp commercial installations in Mumbai."
            },
            {
                "q": "Are hybrid solar systems with battery backup suitable for Mumbai clinics or offices?",
                "a": "Yes. Hybrid solar systems combine Solar PV modules with a hybrid inverter, battery storage, and grid connectivity, giving Mumbai clinics, offices, and homes backup power continuity alongside solar generation."
            },
            {
                "q": "What components are included in a complete Mumbai solar PV installation?",
                "a": "A complete turnkey setup includes Solar PV modules, grid-tied or hybrid inverters, engineered mounting structures, DC and AC cables, electrical protection equipment, earthing, and performance monitoring."
            }
        ]
    },
    {
        "slug": "pcmc",
        "name": "PCMC",
        "region": "PCMC (Pimpri-Chinchwad), Pune",
        "calc_city": "Pune",
        "meta_title": "Industrial & Rooftop Solar EPC in PCMC | ConfiEra PowerTech Solutions",
        "meta_desc": "Industrial rooftop solar, factory tin shed solar installation, commercial plants, and residential solar across PCMC. Engineered Solar EPC from our Rahatni, Pune HQ.",
        "meta_keywords": "solar installation PCMC, industrial rooftop solar PCMC, commercial solar PCMC, residential solar PCMC, solar EPC company PCMC, tin shed solar GI structure PCMC, factory solar PCMC",
        "hero_badge": "Confidence in Every Unit of Power | Rahatni HQ Serving PCMC",
        "hero_h1": "Industrial & Rooftop Solar EPC in <span>PCMC</span>",
        "hero_desc": "Operating directly from Rahatni inside Pimpri-Chinchwad, ConfiEra PowerTech Solutions Pvt Ltd delivers engineered Solar EPC, factory shed rooftop solar, and housing society solar installations across the entire PCMC industrial and residential belt.",
        "hero_alt": "Industrial and rooftop solar installation across PCMC by ConfiEra PowerTech",
        "services_badge": "Solar Solutions Across PCMC",
        "services_h2": "Industrial, Commercial & Home Solar in <span>PCMC</span>",
        "services_desc": "PCMC combines major industrial estates, automotive and manufacturing hubs, warehouses, and thriving residential townships. We engineer custom Solar PV installations matched to your roof structure and electrical load.",
        "service_cards": [
            {
                "title": "Industrial Rooftop Solar in PCMC",
                "desc": "Specialized tin shed solar mounting using GI structures for PCMC factories, workshops, and warehouses — engineered to integrate safely without interrupting production.",
                "alt": "Solar panels on an industrial tin shed roof in PCMC",
                "href": "../service-industrial.html"
            },
            {
                "title": "Residential & Housing Society Solar PCMC",
                "desc": "Turnkey rooftop solar and PM Surya Ghar subsidy-eligible residential installations for PCMC apartments, row houses, and bungalows.",
                "alt": "Residential rooftop solar panels installed in PCMC",
                "href": "../service-residential.html"
            },
            {
                "title": "Commercial & Institutional Solar PCMC",
                "desc": "Reliable grid-tied and hybrid Solar PV plants for offices, hospitals, malls, and educational institutions across Pimpri-Chinchwad.",
                "alt": "Commercial solar power plant on building rooftop in PCMC",
                "href": "../service-commercial.html"
            }
        ],
        "about_badge": "Headquartered Right in PCMC (Rahatni)",
        "about_h2": "Local Solar Engineering Excellence Across <span class=\"about-title-accent\">Pimpri-Chinchwad (PCMC)</span>",
        "about_lead": "With our office right in Rahatni, PCMC (Near Kalewadi Phata), <strong>ConfiEra PowerTech Solutions Pvt Ltd</strong> provides rapid on-site engineering surveys, installation supervision, and long-term O&M support across Pimpri-Chinchwad.",
        "about_sub": "Backbone experience of <strong>10+ years</strong>, <strong>700+ completed installations</strong>, and <strong>17 MW project capacity</strong> allows us to handle everything from 3 kW residential home setups to MW-scale industrial solar power plants in PCMC.",
        "about_alt": "ConfiEra PowerTech solar EPC project team serving PCMC",
        "consult_h2": "Schedule a Free <span>Site Survey Anywhere in PCMC</span>",
        "consult_desc": "Our engineers from Rahatni can visit your PCMC factory shed, commercial building, or home to assess roof structure, electrical load, and expected solar returns.",
        "why_h2": "Why PCMC Industries & Homes Choose <span>ConfiEra</span>",
        "why_desc": "Direct local presence in PCMC combined with proven Solar EPC methodology ensures clean wiring, safe earthing, timely net metering liaisoning, and responsive post-commissioning service.",
        "process_h2": "Our Solar EPC Process in <span>PCMC</span>",
        "faq_h2": "PCMC Solar Installation & EPC <span>FAQs</span>",
        "faqs": [
            {
                "q": "Can PCMC factories with tin or metal sheds install rooftop solar panels?",
                "a": "Yes. We evaluate roof structure, sheet condition, wind factors, and load limits before designing industrial rooftop solar arrays with suitable GI mounting structures tailored for factory sheds and warehouses in PCMC."
            },
            {
                "q": "Will solar installation stop or disrupt factory production in PCMC?",
                "a": "With structured EPC planning, panel mounting and DC cabling take place on the roof while electrical tie-in and commissioning are coordinated carefully to minimize interruption to factory operations."
            },
            {
                "q": "Do you handle residential solar and housing society projects across PCMC?",
                "a": "Yes. From Rahatni, Pimple Saudagar, and Wakad to Chinchwad and Nigdi, we design and install rooftop solar systems for bungalows and housing societies, including PM Surya Ghar subsidy guidance where eligible."
            },
            {
                "q": "What industrial solar capacities can ConfiEra handle in PCMC?",
                "a": "We engineer industrial solar installations ranging from kW-scale workshop rooftops up to MW-scale industrial solar power plants, sized accurately through load and energy assessment."
            },
            {
                "q": "How does net metering work for PCMC electricity consumers?",
                "a": "Grid-tied Solar PV systems export surplus daytime energy back to the grid via a bidirectional meter. We support the complete net metering documentation, coordination, testing, and commissioning workflow."
            },
            {
                "q": "How quickly can an engineer inspect my property in PCMC?",
                "a": "Because our head office is located near Kalewadi Phata in Rahatni, Pune - 411017, our technical survey team can quickly visit sites across PCMC. Call +91 9156171235 to book a visit."
            }
        ]
    },
    {
        "slug": "viman-nagar",
        "name": "Viman Nagar",
        "region": "Viman Nagar, Pune",
        "calc_city": "Pune",
        "meta_title": "Commercial & Rooftop Solar Installation in Viman Nagar | ConfiEra",
        "meta_desc": "Commercial solar power plants, institutional solar, and residential rooftop solar installation in Viman Nagar, Pune. Custom PV design and net metering by ConfiEra PowerTech.",
        "meta_keywords": "solar installation Viman Nagar, commercial solar Viman Nagar, rooftop solar Viman Nagar Pune, solar for offices Viman Nagar, housing society solar Viman Nagar, solar EPC Viman Nagar",
        "hero_badge": "Confidence in Every Unit of Power | Serving Viman Nagar, Pune",
        "hero_h1": "Commercial & Rooftop Solar in <span>Viman Nagar</span>",
        "hero_desc": "ConfiEra PowerTech Solutions Pvt Ltd serves corporate offices, IT workspaces, hotels, educational institutions, and residential societies across Viman Nagar, Pune with engineered Solar PV and commercial solar power plants.",
        "hero_alt": "Commercial building with rooftop solar power plant serving Viman Nagar",
        "services_badge": "Solar Services in Viman Nagar",
        "services_h2": "Tailored Solar Energy Systems in <span>Viman Nagar</span>",
        "services_desc": "Viman Nagar combines high-demand commercial complexes, hospitality properties, colleges, and modern apartment communities — making daytime rooftop solar a smart way to lower recurring electricity bills.",
        "service_cards": [
            {
                "title": "Commercial & Office Solar Viman Nagar",
                "desc": "High-efficiency Solar PV plants engineered for Viman Nagar IT parks, corporate offices, and retail buildings with peak daytime HVAC, lighting, and computing loads.",
                "alt": "Commercial solar panels installed on an office roof in Viman Nagar",
                "href": "../service-commercial.html"
            },
            {
                "title": "Institutional & Hospitality Solar",
                "desc": "Custom rooftop solar power systems for educational campuses, hostels, clinics, and hotels in Viman Nagar to stabilize long-term utility expenses.",
                "alt": "Institutional solar power installation serving Viman Nagar campuses",
                "href": "../service-institutional.html"
            },
            {
                "title": "Residential & Hybrid Solar Viman Nagar",
                "desc": "Clean rooftop solar for housing societies and bungalows in Viman Nagar, plus hybrid inverter + battery options for uninterrupted essential backup power.",
                "alt": "Hybrid and residential rooftop solar system in Viman Nagar",
                "href": "../service-residential.html"
            }
        ],
        "about_badge": "Serving Viman Nagar From Pune HQ",
        "about_h2": "Engineering Dependable Solar Power for <span class=\"about-title-accent\">Viman Nagar Properties</span>",
        "about_lead": "Backed by <strong>10+ years</strong> of EPC experience, <strong>700+ installations</strong>, and <strong>17 MW</strong> executed capacity across Maharashtra, our Pune engineering team serves businesses, institutions, and societies throughout Viman Nagar.",
        "about_sub": "Every building in Viman Nagar has distinct roof geometry, equipment obstructions (chillers, tanks), and electrical connection parameters. We carry out full site evaluations before recommending module layout, inverter sizing, and protection architecture.",
        "about_alt": "Solar EPC engineering and installation serving Viman Nagar Pune",
        "consult_h2": "Book a Free <span>Solar Audit in Viman Nagar</span>",
        "consult_desc": "Connect with ConfiEra's Pune engineering specialists for a roof assessment, shadow check, and techno-commercial solar proposal for your Viman Nagar building.",
        "why_h2": "Why Viman Nagar Businesses & Societies Choose <span>ConfiEra</span>",
        "why_desc": "We deliver structured EPC execution — covering engineering design, quality Tier-1 equipment procurement, neat electrical integration, and reliable O&M support.",
        "process_h2": "Our Solar Implementation Steps in <span>Viman Nagar</span>",
        "faq_h2": "Viman Nagar Solar Installation <span>FAQs</span>",
        "faqs": [
            {
                "q": "Why is commercial rooftop solar well-suited for offices in Viman Nagar?",
                "a": "Offices, IT spaces, and retail outlets in Viman Nagar consume most of their electricity during daytime hours for HVAC, computers, lighting, and elevators — matching peak solar generation hours directly."
            },
            {
                "q": "Can hotels, hospitals, and colleges in Viman Nagar install Solar PV plants?",
                "a": "Yes. Each hotel, clinic, or educational campus has unique load profiles and roof availability. We assess electricity bills, roof area, and electrical infrastructure to engineer a property-specific commercial or institutional solar plant."
            },
            {
                "q": "How do you handle rooftop equipment like AC chillers and water tanks in Viman Nagar?",
                "a": "During our technical site survey in Viman Nagar, we map existing AC outdoor units, lift rooms, and parapet walls to design a shadow-free PV arrangement with safe maintenance pathways and clean cable routing."
            },
            {
                "q": "Can Viman Nagar housing societies reduce common maintenance bills with solar?",
                "a": "Yes. Rooftop solar for housing societies offsets electricity used by lifts, water pumps, and common corridor or basement lighting, subject to available terrace space and applicable society guidelines."
            },
            {
                "q": "Do you provide hybrid solar systems with battery backup in Viman Nagar?",
                "a": "Yes. If your home, clinic, or office in Viman Nagar needs backup power during grid outages alongside solar generation, we design hybrid systems combining PV modules, hybrid inverters, and battery storage."
            },
            {
                "q": "How do I book a site survey in Viman Nagar?",
                "a": "Call +91 9156171235 or submit the consultation form on this page. Our engineers from our Rahatni, Pune office will schedule an on-site visit in Viman Nagar at your convenience."
            }
        ]
    },
    {
        "slug": "balewadi",
        "name": "Balewadi",
        "region": "Balewadi, Pune",
        "calc_city": "Pune",
        "meta_title": "Rooftop Solar & Hybrid Solar Installation in Balewadi | ConfiEra PowerTech",
        "meta_desc": "Rooftop solar installation in Balewadi, Pune for housing societies, modern villas, commercial high-streets, and institutions. Turnkey Solar EPC and net metering support.",
        "meta_keywords": "solar installation Balewadi, rooftop solar Balewadi Pune, housing society solar Balewadi, commercial solar Balewadi, hybrid solar system Balewadi, solar EPC Balewadi",
        "hero_badge": "Confidence in Every Unit of Power | Serving Balewadi, Pune",
        "hero_h1": "Rooftop Solar & Solar EPC in <span>Balewadi</span>",
        "hero_desc": "ConfiEra PowerTech Solutions Pvt Ltd provides tailored residential, society, commercial, and hybrid solar installations across Balewadi, Pune — engineering clean rooftop systems built for long-term performance and safety.",
        "hero_alt": "Rooftop solar PV installation for buildings in Balewadi Pune",
        "services_badge": "Solar Solutions in Balewadi",
        "services_h2": "Clean Solar Power Systems for <span>Balewadi</span>",
        "services_desc": "Across Balewadi's residential towers, independent bungalows, commercial hubs, and institutional campuses, our Solar EPC team designs reliable rooftop solar setups backed by quality equipment and neat installation.",
        "service_cards": [
            {
                "title": "Residential & Society Solar Balewadi",
                "desc": "Grid-tied rooftop solar installations for Balewadi housing societies and bungalows to offset common area power and domestic utility bills.",
                "alt": "Home and housing society rooftop solar installation in Balewadi",
                "href": "../service-residential.html"
            },
            {
                "title": "Commercial Solar in Balewadi",
                "desc": "Custom commercial Solar PV systems for Balewadi business centers, high-street offices, fitness/sports facilities, clinics, and retail spaces.",
                "alt": "Commercial solar power plant serving Balewadi offices and retail",
                "href": "../service-commercial.html"
            },
            {
                "title": "Hybrid & Battery Solar Systems",
                "desc": "Flexible hybrid solar systems integrating solar PV, battery storage, and grid connectivity for homes and offices needing backup power.",
                "alt": "Hybrid solar inverter and battery backup system in Balewadi",
                "href": "../service-residential.html"
            }
        ],
        "about_badge": "Serving Balewadi From Near-By Rahatni HQ",
        "about_h2": "Precision Solar Engineering Serving <span class=\"about-title-accent\">Balewadi Homes & Businesses</span>",
        "about_lead": "Located just minutes away in Rahatni, Pune, <strong>ConfiEra PowerTech Solutions Pvt Ltd</strong> brings <strong>10+ years</strong> of solar engineering expertise, <strong>700+ executed projects</strong>, and <strong>17 MW</strong> installed capacity to clients in Balewadi.",
        "about_sub": "High-rise neighborhoods require careful shadow modeling and sturdy wind-rated mounting. We evaluate your Balewadi roof layout, orientation, electrical infrastructure, and energy goals before deploying a customized system.",
        "about_alt": "Solar EPC team installing rooftop solar in Balewadi corridor",
        "consult_h2": "Book a Free <span>Solar Consultation for Balewadi</span>",
        "consult_desc": "Get an accurate site survey, roof layout evaluation, and savings projection for your Balewadi residence, society, or commercial building.",
        "why_h2": "Why Balewadi Property Owners Choose <span>ConfiEra</span>",
        "why_desc": "From initial site assessment and net metering paperwork to safe DC/AC cabling and post-installation maintenance, we manage every detail with complete technical transparency.",
        "process_h2": "Our Execution Process in <span>Balewadi</span>",
        "faq_h2": "Balewadi Solar Installation <span>FAQs</span>",
        "faqs": [
            {
                "q": "Can high-rise housing societies in Balewadi install rooftop solar?",
                "a": "Yes. Housing societies in Balewadi use rooftop solar on terrace slabs or elevated structures to generate electricity for common area loads such as lifts, water pumps, and basement or corridor lighting."
            },
            {
                "q": "How do you account for shadows from neighboring towers in Balewadi?",
                "a": "Our engineering stage evaluates roof orientation and potential shading from nearby structures so panels are positioned on the most unobstructed zones with properly configured inverter strings."
            },
            {
                "q": "Should Balewadi properties choose on-grid or hybrid solar systems?",
                "a": "Grid-tied Solar PV works well where grid reliability is high and bill reduction via net metering is the main goal. Hybrid solar systems add battery storage when uninterrupted backup for essential loads is required."
            },
            {
                "q": "Are residential solar installations in Balewadi eligible for government subsidy?",
                "a": "Eligible residential rooftop consumers may qualify under current PM Surya Ghar scheme norms depending on customer category, approved components, and capacity limits. We guide clients on applicable guidelines during site evaluation."
            },
            {
                "q": "Do you support commercial complexes and offices along Balewadi High Street?",
                "a": "Yes. We design commercial rooftop solar power plants for offices, retail showrooms, cafes, and institutions in Balewadi based on daytime load and roof capacity."
            },
            {
                "q": "What kind of ongoing support do you provide after commissioning in Balewadi?",
                "a": "We provide system testing, monitoring guidance, and Solar O&M / AMC support to inspect electrical connections, inverters, and array performance over the long term."
            }
        ]
    },
    {
        "slug": "chinchwad",
        "name": "Chinchwad",
        "region": "Chinchwad, Pune (PCMC)",
        "calc_city": "Pune",
        "meta_title": "Industrial Rooftop & Solar Installation in Chinchwad | ConfiEra PowerTech",
        "meta_desc": "Industrial solar installation, factory tin shed GI solar structures, commercial plants, and residential solar in Chinchwad. Turnkey Solar EPC from nearby Rahatni HQ.",
        "meta_keywords": "industrial solar Chinchwad, rooftop solar Chinchwad, tin shed solar Chinchwad, GI structure solar Chinchwad, solar EPC company Chinchwad, residential solar Chinchwad",
        "hero_badge": "Confidence in Every Unit of Power | Serving Chinchwad",
        "hero_h1": "Industrial & Rooftop Solar in <span>Chinchwad</span>",
        "hero_desc": "Located immediately adjacent to Chinchwad in Rahatni, ConfiEra PowerTech Solutions Pvt Ltd delivers industrial rooftop solar, GI shed structures, commercial plants, and residential solar installations across Chinchwad.",
        "hero_alt": "Industrial solar panels on a factory building roof serving Chinchwad",
        "services_badge": "Solar Solutions in Chinchwad",
        "services_h2": "Industrial, Factory & Home Solar in <span>Chinchwad</span>",
        "services_desc": "Chinchwad's manufacturing units, engineering workshops, warehouses, and residential colonies benefit directly from custom-engineered Solar PV systems designed for reliable daytime power generation.",
        "service_cards": [
            {
                "title": "Industrial Tin Shed & Factory Solar",
                "desc": "Engineered GI mounting structures and heavy-duty rooftop solar PV systems for Chinchwad factories, sheds, processing units, and warehouses.",
                "alt": "Solar panels installed on an industrial tin shed roof in Chinchwad",
                "href": "../service-industrial.html"
            },
            {
                "title": "Industrial Solar Power Plants",
                "desc": "Large-capacity captive and industrial solar EPC from load study and electrical design to synchronization, protection, and commissioning.",
                "alt": "Large industrial solar power plant array serving Chinchwad units",
                "href": "../service-ground-mounted.html"
            },
            {
                "title": "Residential & Commercial Solar Chinchwad",
                "desc": "Dependable rooftop solar and hybrid backup setups for Chinchwad independent houses, housing societies, clinics, and commercial buildings.",
                "alt": "Residential and commercial rooftop solar panels in Chinchwad",
                "href": "../service-residential.html"
            }
        ],
        "about_badge": "Right Next Door to Chinchwad",
        "about_h2": "Proven Industrial & Residential Solar EPC in <span class=\"about-title-accent\">Chinchwad</span>",
        "about_lead": "Operating from nearby Rahatni (Pune - 411017), <strong>ConfiEra PowerTech Solutions Pvt Ltd</strong> brings <strong>10+ years</strong> of experience, <strong>700+ installations</strong>, and <strong>17 MW</strong> capacity directly to Chinchwad's industrial and residential sectors.",
        "about_sub": "Industrial facilities consume heavy power for production machinery, compressors, HVAC, and automation. We evaluate structural limits, roof material, existing switchgear, and load profiles before engineering an industrial solar setup that integrates cleanly.",
        "about_alt": "Industrial Solar EPC team executing rooftop project in Chinchwad",
        "consult_h2": "Book an On-Site <span>Solar Assessment in Chinchwad</span>",
        "consult_desc": "Schedule an immediate visit from our nearby Rahatni engineering team to evaluate your Chinchwad factory roof, warehouse shed, or home electricity usage.",
        "why_h2": "Why Chinchwad Factories & Residents Trust <span>ConfiEra</span>",
        "why_desc": "Industrial solar projects demand strict electrical safety, proper grounding, structural care on metal sheds, and zero compromises on component quality — all handled under one EPC roof.",
        "process_h2": "Our Industrial & Rooftop Process in <span>Chinchwad</span>",
        "faq_h2": "Chinchwad Solar Installation <span>FAQs</span>",
        "faqs": [
            {
                "q": "What factors are checked before installing solar on a Chinchwad factory tin shed?",
                "a": "We assess roof size, purlin/truss structure, sheet material and age, wind load conditions, shading, cable paths, inverter placement, and electrical connection limits before engineering the GI mounting structure."
            },
            {
                "q": "Can ConfiEra integrate solar PV with heavy machinery loads in Chinchwad?",
                "a": "Yes. Industrial facilities run motors, compressors, lighting, and automation systems. We conduct a technical energy assessment and design inverter and electrical protection architecture suited to your connected load."
            },
            {
                "q": "Does ConfiEra execute commercial and residential projects in Chinchwad as well?",
                "a": "Yes. Alongside industrial sheds and warehouses, we install rooftop solar and hybrid systems for offices, shops, independent houses, bungalows, and housing societies in Chinchwad."
            },
            {
                "q": "Should factory solar capacity simply fill the entire roof area?",
                "a": "No. System sizing should be determined through technical analysis of actual electricity consumption, sanction load, structural condition, and roof access rather than blindly filling all roof space."
            },
            {
                "q": "How does your testing and commissioning stage protect industrial safety?",
                "a": "Every system undergoes thorough checks for mounting tightness, DC/AC insulation, earthing continuity, electrical protection devices, and inverter operation before final commissioning."
            },
            {
                "q": "How close is ConfiEra's team to Chinchwad for site support?",
                "a": "Our Pune head office in Rahatni (Near Kalewadi Phata) is right next to Chinchwad, allowing fast site surveys, supervision, and responsive O&M / AMC service calls."
            }
        ]
    },
    {
        "slug": "aundh",
        "name": "Aundh",
        "region": "Aundh, Pune",
        "calc_city": "Pune",
        "meta_title": "Residential & Commercial Solar Installation in Aundh | ConfiEra PowerTech",
        "meta_desc": "Residential bungalow solar, housing society rooftop solar, hybrid backup systems, and commercial solar installation in Aundh, Pune. Turnkey Solar EPC by ConfiEra PowerTech.",
        "meta_keywords": "solar installation Aundh, residential solar Aundh Pune, home solar panels Aundh, bungalow solar Aundh, commercial solar Aundh, hybrid solar Aundh, PM Surya Ghar Aundh",
        "hero_badge": "Confidence in Every Unit of Power | Serving Aundh, Pune",
        "hero_h1": "Residential & Commercial Solar in <span>Aundh</span>",
        "hero_desc": "ConfiEra PowerTech Solutions Pvt Ltd delivers customized residential rooftop solar, bungalow hybrid systems, and commercial solar installations across Aundh, Pune — engineered with careful shadow assessment and clean rooftop integration.",
        "hero_alt": "House with rooftop solar panels installed serving Aundh Pune",
        "services_badge": "Solar Services in Aundh",
        "services_h2": "Custom Solar PV Systems for <span>Aundh Properties</span>",
        "services_desc": "Known for independent bungalows, established cooperative housing societies, medical clinics, schools, and retail avenues, Aundh benefits from shadow-aware Solar PV engineering and neat architectural installation.",
        "service_cards": [
            {
                "title": "Bungalow & Home Solar in Aundh",
                "desc": "Clean rooftop Solar PV installations for independent houses, villas, and bungalows in Aundh, with PM Surya Ghar central subsidy guidance and net metering support.",
                "alt": "Independent home and bungalow rooftop solar panels in Aundh",
                "href": "../service-residential.html"
            },
            {
                "title": "Hybrid Solar & Battery Backup",
                "desc": "Hybrid solar inverters paired with battery storage to support homes, clinics, and work-from-home setups in Aundh with uninterrupted power.",
                "alt": "Hybrid solar system with battery backup in Aundh Pune",
                "href": "../service-residential.html"
            },
            {
                "title": "Commercial & Healthcare Solar",
                "desc": "Dependable commercial rooftop solar systems for Aundh retail outlets, diagnostic centers, offices, and schools to manage daytime electricity bills.",
                "alt": "Commercial building rooftop solar power plant in Aundh",
                "href": "../service-commercial.html"
            }
        ],
        "about_badge": "Serving Aundh From Pune HQ",
        "about_h2": "Thoughtfully Engineered Solar Solutions for <span class=\"about-title-accent\">Aundh, Pune</span>",
        "about_lead": "With <strong>10+ years</strong> of EPC experience, <strong>700+ installations</strong>, and <strong>17 MW</strong> capacity, <strong>ConfiEra PowerTech Solutions Pvt Ltd</strong> serves homeowners, societies, and commercial establishments across Aundh from our Rahatni, Pune office.",
        "about_sub": "Tree canopy and varied roof types in Aundh make accurate site assessment essential. We inspect roof orientation, shading from surrounding trees, structural strength, and electrical wiring before designing your Solar PV array.",
        "about_alt": "Residential and commercial solar array engineered for Aundh Pune",
        "consult_h2": "Book a Free <span>Home or Office Solar Survey in Aundh</span>",
        "consult_desc": "Speak with our Pune solar specialists to assess your Aundh bungalow, housing society, or clinic rooftop and explore expected savings and subsidy eligibility.",
        "why_h2": "Why Aundh Homeowners & Businesses Choose <span>ConfiEra</span>",
        "why_desc": "We focus on neat installation, secure mounting, protected cable management, and clear technical guidance — eliminating guesswork in your transition to solar energy.",
        "process_h2": "Our Rooftop Solar Process in <span>Aundh</span>",
        "faq_h2": "Aundh Solar Installation <span>FAQs</span>",
        "faqs": [
            {
                "q": "How do you handle shading from mature trees around bungalows in Aundh?",
                "a": "Aundh has abundant greenery, so our site evaluation inspects tree shadows across the day before selecting panel placement, tilt, elevated structure height, and inverter stringing to protect generation."
            },
            {
                "q": "Can Aundh bungalows and housing societies get PM Surya Ghar subsidy guidance?",
                "a": "Yes. Eligible residential rooftop solar installations may receive financial assistance under official PM Surya Ghar scheme rules. We clarify current eligibility, capacity limits, approved equipment, and documentation steps."
            },
            {
                "q": "Why are hybrid solar systems popular for clinics and homes in Aundh?",
                "a": "Hybrid solar combines solar generation with battery storage and grid power, helping homes, clinics, and offices keep lighting, IT equipment, refrigerators, and essential devices running during power interruptions."
            },
            {
                "q": "What roof types in Aundh can accommodate solar panels?",
                "a": "RCC flat terraces, sloped roofs, and suitable commercial roofs in Aundh can be assessed for mounting hardware tailored to structural safety and aesthetic neatness."
            },
            {
                "q": "How do commercial shops and offices in Aundh benefit from rooftop solar?",
                "a": "Aundh offices, clinics, and retail properties run daytime loads for air conditioning, lighting, and computers. On-grid Solar PV generates power directly during business hours to offset daytime grid usage."
            },
            {
                "q": "How long does the residential solar assessment and installation process take?",
                "a": "After our engineers inspect your Aundh roof and electricity bill, we finalize the custom design, install mounting structures and inverters neatly, and complete safety testing and net metering coordination."
            }
        ]
    },
    {
        "slug": "baner",
        "name": "Baner",
        "region": "Baner, Pune",
        "calc_city": "Pune",
        "meta_title": "Commercial & Residential Solar Installation in Baner | ConfiEra PowerTech",
        "meta_desc": "Commercial solar power plants, residential rooftop solar, and hybrid solar systems in Baner, Pune. Full turnkey Solar EPC, net metering, and O&M by ConfiEra PowerTech.",
        "meta_keywords": "solar installation Baner, commercial solar Baner Pune, rooftop solar Baner, hybrid solar Baner, housing society solar Baner, solar EPC company Baner",
        "hero_badge": "Confidence in Every Unit of Power | Serving Baner, Pune",
        "hero_h1": "Commercial & Rooftop Solar in <span>Baner</span>",
        "hero_desc": "ConfiEra PowerTech Solutions Pvt Ltd serves Baner's rapidly growing IT offices, commercial towers, residential societies, and villas with precision-engineered Solar PV systems, hybrid backup solutions, and complete Solar EPC execution.",
        "hero_alt": "Commercial and residential rooftop solar power plant serving Baner Pune",
        "services_badge": "Solar Services in Baner",
        "services_h2": "Turnkey Solar Solutions for <span>Baner, Pune</span>",
        "services_desc": "With heavy daytime power demand across Baner's corporate offices and high common-area electricity costs in residential complexes, custom Solar PV systems deliver dependable long-term savings.",
        "service_cards": [
            {
                "title": "Commercial Solar Power Plant Baner",
                "desc": "Custom commercial Solar PV systems for Baner IT hubs, corporate buildings, retail showrooms, hotels, and clinics with daytime HVAC and lighting loads.",
                "alt": "Commercial rooftop solar installation in Baner Pune",
                "href": "../service-commercial.html"
            },
            {
                "title": "Residential & Society Solar Baner",
                "desc": "Engineered rooftop solar setups for Baner residential complexes, row houses, and bungalows with complete net metering liaisoning.",
                "alt": "Housing society and home rooftop solar panels in Baner",
                "href": "../service-residential.html"
            },
            {
                "title": "Hybrid Solar & AMC Support",
                "desc": "Hybrid battery-backed solar systems plus preventive Solar O&M / AMC monitoring to keep plants across Baner running reliably.",
                "alt": "Hybrid solar inverter system and maintenance service in Baner",
                "href": "../service-om-amc.html"
            }
        ],
        "about_badge": "Serving Baner From Nearby Rahatni HQ",
        "about_h2": "Reliable Solar EPC Partner for <span class=\"about-title-accent\">Baner Homes & Corporates</span>",
        "about_lead": "Backed by <strong>10+ years</strong> of EPC expertise, <strong>700+ completed installations</strong>, and <strong>17 MW</strong> commissioned capacity, <strong>ConfiEra PowerTech Solutions Pvt Ltd</strong> serves Baner from our nearby Rahatni, Pune headquarters.",
        "about_sub": "Every commercial or residential project in Baner undergoes thorough engineering — analyzing electrical consumption, roof structure, shading, cable routing, safety earthing, and inverter compatibility.",
        "about_alt": "ConfiEra PowerTech turnkey solar installation serving Baner",
        "consult_h2": "Schedule a Free <span>Solar Site Survey in Baner</span>",
        "consult_desc": "Connect with our nearby Pune engineering team for a roof evaluation, custom PV design, and detailed savings calculation for your Baner property.",
        "why_h2": "Why Baner Businesses & Societies Choose <span>ConfiEra</span>",
        "why_desc": "We never push a generic kit — we engineer the right system size and architecture for your roof, electrical setup, and energy management objectives.",
        "process_h2": "Our Turnkey Solar EPC Workflow in <span>Baner</span>",
        "faq_h2": "Baner Solar EPC & Installation <span>FAQs</span>",
        "faqs": [
            {
                "q": "What types of properties in Baner use ConfiEra's commercial solar EPC services?",
                "a": "Offices, IT workspaces, commercial complexes, clinics, restaurants, retail showrooms, and educational centers in Baner use our commercial Solar PV systems to offset high daytime electricity consumption."
            },
            {
                "q": "How do you select the right components for a solar installation in Baner?",
                "a": "During procurement and design, we select suitable Solar PV modules, grid-tied or hybrid inverters, mounting structures, DC/AC cables, electrical protection equipment, and monitoring devices aligned with project technical standards."
            },
            {
                "q": "Can Baner residential societies install rooftop solar without damaging terrace waterproofing?",
                "a": "Yes. Our structural evaluation checks the terrace surface first and recommends proper mounting techniques, clean cable management, and sealed penetrations or non-penetrative ballast designs where appropriate."
            },
            {
                "q": "Is hybrid solar with battery storage available for Baner homes and offices?",
                "a": "Yes. Hybrid solar systems integrate solar panels, hybrid inverters, storage batteries, and grid supply, allowing you to store surplus solar energy for backup during grid power cuts."
            },
            {
                "q": "Do you assist with net metering and inspection before commissioning?",
                "a": "Yes. Our turnkey Solar EPC process covers installation, electrical integration, safety testing, inspection, and coordination for net metering commissioning."
            },
            {
                "q": "Do you provide ongoing O&M and maintenance after installation in Baner?",
                "a": "Yes. Because our office is nearby in Rahatni, Pune, our team provides reliable Solar O&M / AMC support, preventive inspections, and inverter diagnostics for clients across Baner."
            }
        ]
    },
    {
        "slug": "wakad",
        "name": "Wakad",
        "region": "Wakad, Pune (PCMC)",
        "calc_city": "Pune",
        "meta_title": "Housing Society & Residential Solar Installation in Wakad | ConfiEra",
        "meta_desc": "Residential rooftop solar, housing society solar plants, PM Surya Ghar guidance, and commercial solar installation in Wakad, Pune. Turnkey Solar EPC from nearby Rahatni HQ.",
        "meta_keywords": "solar installation Wakad, housing society solar Wakad, residential solar Wakad Pune, rooftop solar Wakad, solar subsidy Wakad, commercial solar Wakad, solar EPC Wakad",
        "hero_badge": "Confidence in Every Unit of Power | Serving Wakad, Pune",
        "hero_h1": "Housing Society & Rooftop Solar in <span>Wakad</span>",
        "hero_desc": "Adjacent to our Rahatni headquarters, ConfiEra PowerTech Solutions Pvt Ltd delivers rooftop solar for Wakad's housing societies, independent homes, schools, and commercial complexes — backed by 10+ years of EPC experience.",
        "hero_alt": "Housing society and home rooftop solar panels installed in Wakad Pune",
        "services_badge": "Solar Solutions in Wakad",
        "services_h2": "Society, Home & Commercial Solar in <span>Wakad</span>",
        "services_desc": "Wakad's multi-wing cooperative housing societies, villas, schools, and commercial centers carry continuous common-area and daytime loads that are ideal for engineered rooftop Solar PV systems.",
        "service_cards": [
            {
                "title": "Housing Society Solar in Wakad",
                "desc": "High-efficiency rooftop solar plants designed for Wakad housing societies to offset lift, water pump, and common lighting electricity costs.",
                "alt": "Rooftop solar installation for a housing society in Wakad",
                "href": "../service-residential.html"
            },
            {
                "title": "Home Solar & PM Surya Ghar Support",
                "desc": "Custom residential rooftop solar systems for Wakad row houses, villas, and eligible homes with step-by-step PM Surya Ghar scheme guidance and net metering.",
                "alt": "Home rooftop solar system installed under PM Surya Ghar guidance in Wakad",
                "href": "../service-residential.html"
            },
            {
                "title": "Commercial & Institutional Solar Wakad",
                "desc": "Reliable commercial Solar PV and hybrid systems for offices, shops, clinics, and educational institutions across the Wakad corridor.",
                "alt": "Commercial solar power installation serving Wakad properties",
                "href": "../service-commercial.html"
            }
        ],
        "about_badge": "Neighboring Our Rahatni, Pune Office",
        "about_h2": "Fast, Dependable Solar EPC Service in <span class=\"about-title-accent\">Wakad</span>",
        "about_lead": "Situated directly adjacent to Wakad in Rahatni (Near Kalewadi Phata, Pune - 411017), <strong>ConfiEra PowerTech Solutions Pvt Ltd</strong> brings <strong>10+ years</strong> of EPC experience, <strong>700+ executed projects</strong>, and <strong>17 MW</strong> capacity right to your doorstep.",
        "about_sub": "Whether sizing a common-meter plant for a Wakad residential society or designing an individual home rooftop setup, our engineers verify roof space, orientation, shading, structural reliability, and electrical safety before installation.",
        "about_alt": "ConfiEra PowerTech rooftop solar installation serving Wakad residents",
        "consult_h2": "Book a Free <span>Site Survey in Wakad</span>",
        "consult_desc": "Our nearby Rahatni team can visit your Wakad housing society, home, or commercial building to conduct a technical roof assessment and share a customized savings plan.",
        "why_h2": "Why Wakad Societies & Homeowners Choose <span>ConfiEra</span>",
        "why_desc": "Being right next door to Wakad enables rapid site inspections, closely supervised installation, transparent documentation support, and responsive ongoing maintenance.",
        "process_h2": "Our Solar EPC Workflow in <span>Wakad</span>",
        "faq_h2": "Wakad Solar Installation <span>FAQs</span>",
        "faqs": [
            {
                "q": "How do Wakad housing societies benefit from rooftop solar installations?",
                "a": "Large societies in Wakad spend heavily every month on common electricity meters for elevators, water pumps, and common area lighting. Rooftop solar generates clean power on unused terrace space to offset those recurring costs."
            },
            {
                "q": "Can individual homeowners in Wakad apply under the PM Surya Ghar scheme?",
                "a": "Eligible residential rooftop consumers in Wakad may qualify for central subsidy benefits subject to current PM Surya Ghar eligibility norms, permitted capacity, and approved equipment. Our team helps review eligibility before installation."
            },
            {
                "q": "Is elevated solar mounting available so Wakad society terraces remain usable?",
                "a": "Yes. Depending on structural evaluation and society requirements, elevated rooftop solar structures can be engineered to generate power overhead while keeping space clear for maintenance and access."
            },
            {
                "q": "Do you also install solar systems for shops, offices, and schools in Wakad?",
                "a": "Yes. We design commercial and institutional Solar PV setups for offices, retail spaces, clinics, and schools across Wakad based on actual electricity consumption and roof capacity."
            },
            {
                "q": "Can I combine solar panels with battery backup in Wakad?",
                "a": "Yes. Our hybrid solar systems connect PV panels, a hybrid inverter, battery storage, and grid power so essential lights, Wi-Fi, appliances, or office equipment remain supported during power outages."
            },
            {
                "q": "How soon can ConfiEra visit a property in Wakad for a technical survey?",
                "a": "Since our Pune office is right next to Wakad in Rahatni (Near Kalewadi Phata), our solar engineers can schedule a site evaluation promptly. Call +91 9156171235 to arrange your visit."
            }
        ]
    }
]


def build_schema(loc):
    url = f"https://confierapowertech.com/locations/{loc['slug']}.html"
    graph = [
        {
            "@type": "Organization",
            "@id": "https://confierapowertech.com/#organization",
            "name": "ConfiEra PowerTech Solutions Pvt Ltd",
            "url": "https://confierapowertech.com/",
            "logo": "https://confierapowertech.com/assets/confiera-powertech-full-logo.png",
            "telephone": "+919156171235",
            "email": "sales@confierapowertech.com",
            "address": {
                "@type": "PostalAddress",
                "streetAddress": "Sadgurukrupa bldg, Gurudatta housing society, Near Kalewadi phata, Rahatni",
                "addressLocality": "Rahatni, Pune",
                "postalCode": "411017",
                "addressCountry": "IN"
            },
            "sameAs": [
                "https://www.linkedin.com/company/122023959/admin/dashboard/",
                "https://www.instagram.com/confierapowertech/",
                "https://www.facebook.com/profile.php?id=61589742416932",
                "https://www.youtube.com/@ConfiEraPowerTech"
            ]
        },
        {
            "@type": "WebPage",
            "@id": f"{url}#webpage",
            "url": url,
            "name": loc["meta_title"],
            "description": loc["meta_desc"],
            "isPartOf": {
                "@id": "https://confierapowertech.com/#organization"
            },
            "inLanguage": "en-IN"
        },
        {
            "@type": "Service",
            "name": f"Solar EPC & Solar Panel Installation in {loc['name']}",
            "serviceType": "Solar EPC, Rooftop Solar, Commercial Solar, Industrial Solar & Hybrid Solar Installation",
            "description": loc["meta_desc"],
            "provider": {
                "@id": "https://confierapowertech.com/#organization"
            },
            "areaServed": {
                "@type": "Place",
                "name": loc["region"]
            }
        },
        {
            "@type": "BreadcrumbList",
            "itemListElement": [
                {
                    "@type": "ListItem",
                    "position": 1,
                    "name": "Home",
                    "item": "https://confierapowertech.com/"
                },
                {
                    "@type": "ListItem",
                    "position": 2,
                    "name": f"Solar Services in {loc['name']}",
                    "item": url
                }
            ]
        },
        {
            "@type": "FAQPage",
            "mainEntity": [
                {
                    "@type": "Question",
                    "name": faq["q"],
                    "acceptedAnswer": {
                        "@type": "Answer",
                        "text": faq["a"]
                    }
                }
                for faq in loc["faqs"]
            ]
        }
    ]
    data = {
        "@context": "https://schema.org",
        "@graph": graph
    }
    return json.dumps(data, indent=6, ensure_ascii=False)


def build_locations_links_section(current_slug):
    items_html = []
    for loc in LOCATIONS:
        is_current = (loc["slug"] == current_slug)
        href = f"{loc['slug']}.html"
        active_cls = " location-pill-active" if is_current else ""
        items_html.append(
            f'                    <a href="{href}" class="location-pill-link{active_cls}">'
            f'<i class="ri-map-pin-2-line"></i> Solar EPC in {loc["name"]}</a>'
        )
    links_str = "\n".join(items_html)
    return f"""        <!-- ========================= [ Service Locations Directory Start ] ========================= -->
        <section class="work-data about-data location-coverage-section">
            <div class="container">
                <div class="success-detail fade_down">
                    <div class="box-data-design">
                        <div class="dot-data"></div>
                        <p class="title-font">Service Locations</p>
                    </div>
                    <h2 class="title-about">
                        Solar EPC Coverage Across <span>Pune, PCMC &amp; Mumbai</span>
                    </h2>
                    <p class="tile-data-about text-center why-choose-desc" style="max-width: 820px; margin: 15px auto 0 auto;">
                        From our head office in Rahatni, Pune, ConfiEra PowerTech Solutions Pvt Ltd delivers engineered rooftop solar, commercial plants, and industrial solar installations across all nine major service zones:
                    </p>
                </div>
                <div class="location-pills-grid fade_down">
{links_str}
                </div>
            </div>
        </section>
        <!-- ========================= [ Service Locations Directory Exit ] ========================= -->"""


def render_page(loc):
    canonical = f"https://confierapowertech.com/locations/{loc['slug']}.html"
    schema_str = build_schema(loc)

    faq_items_html = []
    for faq in loc["faqs"]:
        faq_items_html.append(f"""                            <div class="faq-item  fade_down">
                                <div class="faq-question">
                                    <p>{faq['q']}</p>
                                    <div class="closed-data">
                                        <img src="../assets/images/faq/plus.png" alt="plus" class="data-open-faq">
                                        <img src="../assets/images/faq/close-plus.png" alt="plus" class="data-close-faq">
                                    </div>
                                </div>
                                <div class="line-faq">
                                </div>
                                <div class="faq-answer">{faq['a']}</div>
                            </div>""")
    faqs_block = "\n".join(faq_items_html)

    c0, c1, c2 = loc["service_cards"]
    loc_directory = build_locations_links_section(loc["slug"])

    html = f"""<!DOCTYPE html>
<html lang="en">

<head>
    <meta charset="UTF-8">
    <link rel="shortcut icon" href="../assets/confiera-powertech-only-logo.png" type="image/x-icon">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <meta name="google-site-verification" content="qe7cig2px53aKU_KDNvAuEquLdTioA5a8a3h0toDW_Q">
    <title>{loc['meta_title']}</title>
    <meta name="description" content="{loc['meta_desc']}">
    <meta name="keywords" content="{loc['meta_keywords']}">
    <meta name="robots" content="index, follow">
    <link rel="canonical" href="{canonical}">

    <!-- Open Graph / Facebook -->
    <meta property="og:type" content="website">
    <meta property="og:url" content="{canonical}">
    <meta property="og:site_name" content="ConfiEra PowerTech Solutions Pvt Ltd">
    <meta property="og:title" content="{loc['meta_title']}">
    <meta property="og:description" content="{loc['meta_desc']}">
    <meta property="og:image" content="https://confierapowertech.com/assets/confiera-powertech-full-logo.png">
    <meta property="og:locale" content="en_IN">

    <!-- Twitter -->
    <meta name="twitter:card" content="summary_large_image">
    <meta name="twitter:title" content="{loc['meta_title']}">
    <meta name="twitter:description" content="{loc['meta_desc']}">
    <meta name="twitter:image" content="https://confierapowertech.com/assets/confiera-powertech-full-logo.png">

    <!-- Google Fonts -->
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:ital,wght@0,200..800;1,200..800&display=swap" rel="stylesheet">
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/remixicon/3.6.0/remixicon.css">

    <!-- Stylesheets -->
    <link rel="stylesheet" href="../assets/css/bootstrap.min.css">
    <link rel="stylesheet" href="../assets/css/magnific-popup.css">
    <link rel="stylesheet" href="../assets/css/slick.css">
    <link rel="stylesheet" href="../assets/css/style.css">
    <link rel="stylesheet" href="../assets/css/media.css">
    <link rel="stylesheet" href="../assets/css/solar-calculator.css">
    <link rel="stylesheet" href="../assets/css/about-restructured.css">

    <!-- Location Page Relative Background & Internal Directory Styling -->
    <style>
        .main-div-appoint {{
            background-image: url('../assets/imagess/DSC00008.JPG') !important;
        }}
        .location-coverage-section {{
            padding-top: 60px;
            padding-bottom: 60px;
        }}
        .location-pills-grid {{
            display: flex;
            flex-wrap: wrap;
            justify-content: center;
            gap: 14px;
            margin-top: 32px;
        }}
        .location-pill-link {{
            display: inline-flex;
            align-items: center;
            gap: 8px;
            padding: 12px 22px;
            border-radius: 50px;
            background: #F4F7F2;
            border: 1px solid #DCE6D5;
            color: #151515;
            font-weight: 600;
            font-size: 15px;
            text-decoration: none;
            transition: all 0.25s ease;
        }}
        .location-pill-link i {{
            color: #3E8210;
            font-size: 17px;
        }}
        .location-pill-link:hover,
        .location-pill-link.location-pill-active {{
            background: #3E8210;
            border-color: #3E8210;
            color: #FFFFFF;
            transform: translateY(-2px);
        }}
        .location-pill-link:hover i,
        .location-pill-link.location-pill-active i {{
            color: #9FD456;
        }}
        @media (max-width: 576px) {{
            .location-pill-link {{
                padding: 10px 16px;
                font-size: 14px;
            }}
        }}
    </style>

    <!-- Google tag (gtag.js) -->
    <script async src="https://www.googletagmanager.com/gtag/js?id=G-4VQZPR2SEB"></script>
    <script>
      window.dataLayer = window.dataLayer || [];
      function gtag(){{dataLayer.push(arguments);}}
      gtag('js', new Date());
      gtag('config', 'G-4VQZPR2SEB');
    </script>

    <!-- Structured Data (Organization, WebPage, Service, BreadcrumbList, FAQPage) -->
    <script type="application/ld+json">
{schema_str}
    </script>
</head>


<body>
    <!-- ========================= [ Loader Section Start ] ========================= -->
    <div class="preloader" id="preloader">
        <div class="loader">
            <img src="../assets/images/header/loader.svg" alt="loader">
        </div>
    </div>
    <!-- ========================= [ Loader Section Exit ] ========================= -->
    <!-- ========================= [ Header Section Start ] ========================= -->
    <div class="header" id="header">
        <div class="design-data" data-header>
            <div class="logo-nav">
                <a href="../index.html" class="logo-data">
                        <img src="../assets/confiera-powertech-full-logo.png" alt="ConfiEra PowerTech Solutions Pvt Ltd">
                    </a>
                <ul class="ul-nav">
                    <li class="li-nav">
                        <a href="../index.html" class="navbar-anchor">Home</a>
                    </li>
                    <li class="li-nav">
                        <a href="../about.html" class="navbar-anchor">About</a>
                    </li>
                    <li class="li-nav">
                        <a href="../service.html" class="navbar-anchor">Services <i class="ri-arrow-down-s-line"></i></a>
                        <ul class="ul-design">
                            <li class="li-design">
                                <a href="../service-residential.html" class="anchor-design">Residential &amp; Society Solar <i class="ri-arrow-right-s-line"></i></a>
                            </li>
                            <li class="li-design">
                                <a href="../service-commercial.html" class="anchor-design">Commercial Solar <i class="ri-arrow-right-s-line"></i></a>
                            </li>
                            <li class="li-design">
                                <a href="../service-industrial.html" class="anchor-design">Industrial Solar <i class="ri-arrow-right-s-line"></i></a>
                            </li>
                            <li class="li-design">
                                <a href="../service-institutional.html" class="anchor-design">Institutional Solar <i class="ri-arrow-right-s-line"></i></a>
                            </li>
                            <li class="li-design">
                                <a href="../service-ground-mounted.html" class="anchor-design">Ground-Mounted Solar <i class="ri-arrow-right-s-line"></i></a>
                            </li>
                            <li class="li-design">
                                <a href="../service-om-amc.html" class="anchor-design">Solar O&amp;M / AMC <i class="ri-arrow-right-s-line"></i></a>
                            </li>
                            <li class="li-design" style="border-top: 1px solid #EAEAEA; padding-top: 4px; margin-top: 2px;">
                                <a href="../service.html" class="anchor-design" style="color: #3E8210; font-weight: 700;">View All Services <i class="ri-arrow-right-line"></i></a>
                            </li>
                        </ul>
                    </li>
                    <li class="li-nav">
                        <a href="../projects.html" class="navbar-anchor">Projects</a>
                    </li>
                    <li class="li-nav">
                        <a href="../contact.html" class="navbar-anchor">Contact</a>
                    </li>
                </ul>
            </div>
            <div class="contact-data">
                <a href="../contact.html" class="button-design">
                        <span class="btn-text">Contact Us</span>
                        <img src="../assets/images/hero/btn-image-two.svg" alt="Contact ConfiEra PowerTech">
                    </a>
                <a href="javascript:void(0)" class="menu-design">
                        <img src="../assets/images/hero/menu.svg" alt="menu">
                    </a>
            </div>
        </div>
    </div>
    <!-- ================== menubar Responsive Start ================== -->
    <div class="menu" id="menu">
        <div class="left-design">
            <div class="d-flex align-items-center justify-content-between">
                <a href="../index.html" class="logo-data">
                        <img src="../assets/confiera-powertech-full-logo.png" alt="ConfiEra PowerTech Solutions Pvt Ltd">
                    </a>
                <div class="data-close docts-responsive">
                    <button class="close-btn ">
                            <span class="data-closed data-btn">close</span>
                            <img src="../assets/images/header/close-white.svg" alt="close">
                        </button>
                </div>
            </div>
            <div class="data-page">
                <ul class="menu-ul">
                    <li class="menu-li">
                        <a href="../index.html" class="menu-anhor">
                            <p class="text-menu">Home</p>
                        </a>
                    </li>
                    <li class="menu-li">
                        <a href="../about.html" class="menu-anhor">
                            <p class="text-menu">About</p>
                        </a>
                    </li>
                    <li class="menu-li">
                        <a href="javascript:void(0)" class="menu-anhor d-flex justify-content-between align-items-center">
                            <p class="text-menu">Services</p>
                            <i class="ri-arrow-down-s-line" style="font-size: 22px; color: #FFF;"></i>
                        </a>
                        <ul class="under-menu-li">
                            <li><a href="../service-residential.html" class="ander-li-achor">Residential &amp; Society Solar</a></li>
                            <li><a href="../service-commercial.html" class="ander-li-achor">Commercial Solar</a></li>
                            <li><a href="../service-industrial.html" class="ander-li-achor">Industrial Solar</a></li>
                            <li><a href="../service-institutional.html" class="ander-li-achor">Institutional Solar</a></li>
                            <li><a href="../service-ground-mounted.html" class="ander-li-achor">Ground-Mounted Solar</a></li>
                            <li><a href="../service-om-amc.html" class="ander-li-achor">Solar O&amp;M / AMC</a></li>
                            <li><a href="../service.html" class="ander-li-achor" style="color: #9FD456;">View All Services &rarr;</a></li>
                        </ul>
                    </li>
                    <li class="menu-li">
                        <a href="../projects.html" class="menu-anhor">
                            <p class="text-menu">Projects</p>
                        </a>
                    </li>
                    <li class="menu-li">
                        <a href="../contact.html" class="menu-anhor">
                            <p class="text-menu">Contact</p>
                        </a>
                    </li>
                </ul>
            </div>
            <div class="data-main-contact">
                <p class="mex-tilte">Get In Touch</p>
                <div class="design-call-left">
                    <p>Phone</p>
                    <a href="tel:+919156171235" class="call-data-left">+91 9156171235 / +91 9096251235</a>
                </div>
                <div class="design-call-left">
                    <p>Email</p>
                    <a href="mailto:sales@confierapowertech.com" class="call-data-left">sales@confierapowertech.com</a>
                </div>
                <div class="design-call-left">
                    <p>Head Office Address</p>
                    <a href="https://surl.lt/oxhddu" target="_blank" class="call-data-left">Sadgurukrupa bldg, Gurudatta Soc, Near Kalewadi Phata, Rahatni, Pune - 411017</a>
                </div>
            </div>
        </div>
        <div class="right-design">
            <div class="data-close">
                <button class="close-btn">
                        <span class="data-closed">close</span>
                        <img src="../assets/images/header/close.svg" alt="close">
                    </button>
            </div>
            <div class="data-contact">
                <p class="title-get-data">Get In Touch</p>
                <div class="design-call">
                    <p>Phone</p>
                    <a href="tel:+919156171235" class="call-data">+91 9156171235 / +91 9096251235</a>
                </div>
                <div class="design-call">
                    <p>Email</p>
                    <a href="mailto:sales@confierapowertech.com" class="call-data">sales@confierapowertech.com</a>
                </div>
                <div class="design-call">
                    <p>Head Office Address</p>
                    <a href="https://surl.lt/oxhddu" target="_blank" class="call-data">Sadgurukrupa bldg, Gurudatta Soc, Near Kalewadi Phata, Rahatni, Pune - 411017</a>
                </div>
                <div class="design-call">
                    <p>Follow us</p>
                    <div class="social-data-design">
                        <a href="https://www.linkedin.com/company/122023959/admin/dashboard/" target="_blank" class="social-design" title="LinkedIn">
                                <i class="ri-linkedin-fill"></i>
                            </a>
                        <a href="https://www.instagram.com/confierapowertech/" target="_blank" class="social-design" title="Instagram">
                                <i class="ri-instagram-line"></i>
                            </a>
                        <a href="https://www.facebook.com/profile.php?id=61589742416932" target="_blank" class="social-design" title="Facebook">
                                <i class="ri-facebook-fill"></i>
                            </a>
                        <a href="https://www.youtube.com/@ConfiEraPowerTech" target="_blank" class="social-design" title="YouTube">
                                <i class="ri-youtube-fill"></i>
                            </a>
                        <a href="https://wa.me/919156171235" target="_blank" class="social-design" title="WhatsApp">
                                <i class="ri-whatsapp-line"></i>
                            </a>
                    </div>
                </div>
            </div>
        </div>
    </div>
    <!-- ================== menubar Responsive Exit ================== -->
    <!-- ========================= [ Header Section Exit ] ========================= -->
    <div class="js-scroll">
        <!-- ========================= [ hero Section Start ] ========================= -->
        <div class="bg-container data-gap m-0">
            <div class="image-home">
                <video class="hero-bg-video" autoplay muted loop playsinline preload="auto">
                    <source src="../assets/imagess/dji_fly_20261001_082424_0128_1790865792294_video.MP4" type="video/mp4">
                </video>
                <div class="container position-relative" style="z-index: 5;">
                    <div class="data-hero-home">
                        <div class="home-made-services animation-data">
                            <img src="../assets/images/hero/power-battry.png" alt="{loc['hero_alt']}">
                            <p class="home-made-title">{loc['hero_badge']}</p>
                        </div>
                        <h1 class="home-hero-title animation-data">{loc['hero_h1']}</h1>
                        <p class="home-desc-made animation-data">{loc['hero_desc']}</p>
                        <a href="../contact.html" class="button d-inline-flex">
                                <span class="btn-text">Book Free Site Survey</span>
                                <img src="../assets/images/hero/btn-image.svg" alt="Book Solar Consultation in {loc['name']}">
                            </a>
                    </div>
                </div>
                <div class="text-relable-data">
                    <p class="home-renewable">Confiera</p>
                </div>
            </div>
        </div>
        <!-- ========================= [ hero Section Exit ] ========================= -->
        <!-- ========================= [ Services Section Start ] ========================= -->
        <div class="bg-container pt-0 pb-0" id="services">
            <div class="data-box-services">
                <div class="services">
                    <div class="overlay-data"></div>
                    <div class="data-design-margin">
                        <div class="container">
                            <div class="main-box fade_down">
                                <div class="box-design">
                                    <div class="dot"></div>
                                    <p class="title-font">{loc['services_badge']}</p>
                                </div>
                            </div>
                            <div class="max-width-data fade_down">
                                <h2 class="title-font-sec">{loc['services_h2']}</h2>
                            </div>
                            <p class="desc-title fade_down">{loc['services_desc']}</p>
                        </div>
                    </div>
                </div>
                <div class="services-boxes">
                    <div class="container">
                        <div class="row box-services">
                            <div class="col-xl-4 col-lg-4 col-md-6 col-12">
                                <div class="boxdesign-services zoom_in">
                                    <img src="../assets/images/services/services-1.svg" alt="{c0['alt']}">
                                    <p class="solar-services">{c0['title']}</p>
                                    <p class="solar-desc">{c0['desc']}</p>
                                    <a href="{c0['href']}" class="services-btn">
                                        <p>Read More</p>
                                        <img src="../assets/images/services/trac.png" alt="{c0['title']}">
                                    </a>
                                </div>
                            </div>
                            <div class="col-xl-4 col-lg-4 col-md-6 col-12">
                                <div class="boxdesign-services-center zoom_in">
                                    <img src="../assets/images/services/services-2.svg" alt="{c1['alt']}">
                                    <p class="solar-services-center">{c1['title']}</p>
                                    <p class="solar-desc-center">{c1['desc']}</p>
                                    <a href="{c1['href']}" class="services-btn-center">
                                        <p>Read More</p>
                                        <img src="../assets/images/services/trac.png" alt="{c1['title']}">
                                    </a>
                                </div>
                            </div>
                            <div class="col-xl-4 col-lg-4 col-md-6 col-12">
                                <div class="boxdesign-services zoom_in">
                                    <img src="../assets/images/services/services-3.svg" alt="{c2['alt']}">
                                    <p class="solar-services">{c2['title']}</p>
                                    <p class="solar-desc">{c2['desc']}</p>
                                    <a href="{c2['href']}" class="services-btn">
                                        <p>Read More</p>
                                        <img src="../assets/images/services/trac.png" alt="{c2['title']}">
                                    </a>
                                </div>
                            </div>
                        </div>
                    </div>
                </div>
            </div>
        </div>
        <!-- ========================= [ Services Section Exit ] ========================= -->
        <!-- ========================= [ About Section Start ] ========================= -->
        <section class="about-data about-home-restructured" id="about-data">
            <div class="container">
                <div class="row align-items-center about-main-row">
                    <!-- Left Column: Story, Capabilities & CTA -->
                    <div class="col-xl-6 col-lg-6 col-12">
                        <div class="about-left-content">
                            <!-- Section Tag / Badge -->
                            <div class="about-pill-badge fade_down">
                                <span class="about-pulse-dot"></span>
                                <span class="about-pill-text">{loc['about_badge']}</span>
                            </div>

                            <!-- Main Heading -->
                            <h2 class="about-main-title fade_down">
                                {loc['about_h2']}
                            </h2>

                            <!-- Descriptions -->
                            <p class="about-lead-text fade_down">
                                {loc['about_lead']}
                            </p>
                            <p class="about-sub-text fade_down">
                                {loc['about_sub']}
                            </p>

                            <!-- Key Capabilities / Feature Pills Grid -->
                            <div class="about-features-grid fade_down">
                                <div class="about-feature-item">
                                    <div class="feature-icon-box">
                                        <i class="ri-sun-line"></i>
                                    </div>
                                    <div class="feature-text-box">
                                        <h6>Turnkey Solar EPC</h6>
                                        <p>Engineering, procurement &amp; installation</p>
                                    </div>
                                </div>
                                <div class="about-feature-item">
                                    <div class="feature-icon-box">
                                        <i class="ri-file-shield-line"></i>
                                    </div>
                                    <div class="feature-text-box">
                                        <h6>Net Metering Support</h6>
                                        <p>Documentation &amp; DISCOM liaisoning</p>
                                    </div>
                                </div>
                                <div class="about-feature-item">
                                    <div class="feature-icon-box">
                                        <i class="ri-shield-check-line"></i>
                                    </div>
                                    <div class="feature-text-box">
                                        <h6>Safety &amp; GI Structures</h6>
                                        <p>Certified PV modules, earthing &amp; protection</p>
                                    </div>
                                </div>
                                <div class="about-feature-item">
                                    <div class="feature-icon-box">
                                        <i class="ri-tools-line"></i>
                                    </div>
                                    <div class="feature-text-box">
                                        <h6>Testing &amp; O&amp;M Support</h6>
                                        <p>Commissioning &amp; preventive maintenance</p>
                                    </div>
                                </div>
                            </div>

                            <!-- CTA and Experience Pill -->
                            <div class="about-action-row fade_down">
                                <a href="../about.html" class="button d-inline-flex about-cta-btn">
                                    <span class="btn-text">Discover More</span>
                                    <img src="../assets/images/hero/btn-image.svg" alt="About ConfiEra PowerTech Solutions">
                                </a>
                                <div class="about-exp-pill">
                                    <div class="exp-pill-num"><span class="counter-js" data-count="10">10</span>+</div>
                                    <div class="exp-pill-label">Years of<br>Solar Excellence</div>
                                </div>
                            </div>
                        </div>
                    </div>

                    <!-- Right Column: Elevated Solar Visual -->
                    <div class="col-xl-6 col-lg-6 col-12">
                        <div class="about-right-showcase zoom_in">
                            <div class="showcase-visual-card">
                                <img src="../assets/imagess/DSC00003.JPG" alt="{loc['about_alt']}" class="showcase-img">
                                <div class="showcase-overlay"></div>
                                <div class="showcase-badge-corner">
                                    <i class="ri-verified-badge-fill"></i>
                                    <span>Serving {loc['name']}</span>
                                </div>
                            </div>
                        </div>
                    </div>
                </div>
            </div>
        </section>
        <!-- ========================= [ About Section Exit ] ========================= -->
        <!-- ========================= [ Appointment Section Start ] ========================= -->
        <div class="make-appoint bg-container pt-0 pb-0" id="make-appoint">
            <div class="w-apoint">
                <div class="main-div-appoint"></div>
            </div>
        </div>
        <div class="container">
            <div class="appoint-ment-data zoom_in">
                <div class="appoit-detail">
                    <h2 class="title-about mt-0">
                        {loc['consult_h2']}
                    </h2>
                    <p class="title-desc">{loc['consult_desc']}</p>
                    <div class="main-appointment row">
                        <div class="col-lg-6 col-md-6 input-appoint">
                            <div class="data-max">
                                <input type="text" placeholder="Your Name" autocomplete="name">
                                <div class="property-detail">
                                    <img src="../assets/images/appointment/user.svg" alt="user">
                                </div>
                            </div>
                        </div>
                        <div class="col-lg-6 col-md-6 input-appoint">
                            <div class="data-max">
                                <input type="email" id="email" name="email" placeholder="Email Address" autocomplete="email">
                                <div class="property-detail">
                                    <img src="../assets/images/appointment/mail.svg" alt="email">
                                </div>
                            </div>
                        </div>
                        <div class="col-lg-6 col-md-6 input-appoint">
                            <div class="data-max">
                                <input type="tel" id="phone" name="phone" placeholder="Phone Number" autocomplete="tel">
                                <div class="property-detail">
                                    <img src="../assets/images/appointment/call.svg" alt="phone">
                                </div>
                            </div>
                        </div>
                        <div class="col-lg-6 col-md-6 input-appoint">
                            <div class="data-max name-class">
                                <input type="text" id="datepicker" autocomplete="off" class="mega-input" placeholder="Preferred Date">
                                <div class="property-detail">
                                    <img src="../assets/images/appointment/date.svg" alt="date">
                                </div>
                            </div>
                        </div>
                        <div class="col-lg-6 col-md-6 input-appoint">
                            <div class="data-max">
                                <select class="select-home">
                                        <option value="Sector / Property Type" selected>Select Sector / Property Type</option>
                                        <option value="Residential">Residential &amp; Society Solar</option>
                                        <option value="Commercial">Commercial Solar</option>
                                        <option value="Industrial">Industrial Solar</option>
                                        <option value="Institutional">Institutional Solar</option>
                                    </select>
                                <div class="property-detail">
                                    <img src="../assets/images/appointment/home.svg" alt="property type">
                                </div>
                                <div class="down-btn">
                                    <img src="../assets/images/appointment/down.svg" alt="select">
                                </div>
                            </div>
                        </div>
                        <div class="col-lg-6 col-md-6 input-appoint">
                            <div class="data-max">
                                <input type="number" placeholder="Monthly Electricity Bill (₹)" min="1" step="1" class="no-spinner">
                                <div class="property-detail">
                                    <img src="../assets/images/appointment/bill.svg" alt="bill">
                                </div>
                            </div>
                        </div>
                        <div class="col-12 input-appoint-data">
                            <div class="data-max">
                                <textarea placeholder="Tell us about your {loc['name']} roof space and solar requirements..." class="textarea-box"></textarea>
                                <div class="property-detail">
                                    <img src="../assets/images/appointment/message.svg" alt="message">
                                </div>
                            </div>
                        </div>
                        <div class="butn-submit">
                            <a href="../contact.html" class="button mt-0">
                                    <span class="btn-text">Submit Request</span>
                                    <img src="../assets/images/hero/btn-image.svg" alt="Submit Solar Request">
                                </a>
                        </div>
                    </div>
                </div>
            </div>
        </div>
        <!-- ========================= [ Appointment Section Exit ] ========================= -->
        <!-- ========================= [ Why Choose Section Start ] ========================= -->
        <div class="work-data about-data" id="why-choose" style="margin-top: 20px;">
            <div class="container">
                <div class="success-detail fade_down">
                    <div class="box-data-design">
                        <div class="dot-data"></div>
                        <p class="title-font">Why Choose Us in {loc['name']}</p>
                    </div>
                    <h2 class="title-about">
                        {loc['why_h2']}
                    </h2>
                    <p class="tile-data-about text-center why-choose-desc" style="max-width: 820px; margin: 15px auto 0 auto;">
                        {loc['why_desc']}
                    </p>
                </div>
                <div class="testimonial-main prosess-main-data row">
                    <div class="col-xl-3 col-lg-6 col-md-6 col-sm-6">
                        <div class="work-detail zoom_in">
                            <div class="image-prosess">
                                <img src="../assets/IMG_20230724_103917.jpg" alt="10+ Years Solar EPC Experience">
                            </div>
                            <div class="proses-detail">
                                <div class="number-proses">
                                    01
                                </div>
                                <p class="title-proses">10+ Years Experience</p>
                                <p class="prosess-desc">Proven engineering expertise across residential, commercial, industrial, and institutional solar installations.</p>
                            </div>
                        </div>
                    </div>
                    <div class="col-xl-3 col-lg-6 col-md-6 col-sm-6">
                        <div class="work-detail zoom_in">
                            <div class="image-prosess">
                                <img src="../assets/IMG_20230803_093259.jpg" alt="700+ Solar Projects Executed">
                            </div>
                            <div class="proses-detail">
                                <div class="number-proses">
                                    02
                                </div>
                                <p class="title-proses">700+ Projects Done</p>
                                <p class="prosess-desc">A trusted track record of delivering successful, high-yield solar energy projects across Maharashtra.</p>
                            </div>
                        </div>
                    </div>
                    <div class="col-xl-3 col-lg-6 col-md-6 col-sm-6">
                        <div class="work-detail zoom_in">
                            <div class="image-prosess">
                                <img src="../assets/IMG_20230724_110657.jpg" alt="17 MW Installed Solar Capacity">
                            </div>
                            <div class="proses-detail">
                                <div class="number-proses">
                                    03
                                </div>
                                <p class="title-proses">17 MW Capacity</p>
                                <p class="prosess-desc">Extensive scale handling turnkey installations from residential rooftops to megawatt-scale industrial plants.</p>
                            </div>
                        </div>
                    </div>
                    <div class="col-xl-3 col-lg-6 col-md-6 col-sm-6">
                        <div class="work-detail zoom_in">
                            <div class="image-prosess">
                                <img src="../assets/IMG_20240113_151339.jpg" alt="End-to-End Solar EPC in {loc['name']}">
                            </div>
                            <div class="proses-detail">
                                <div class="number-proses">
                                    04
                                </div>
                                <p class="title-proses">End-to-End EPC</p>
                                <p class="prosess-desc">Complete design, net metering liaisoning, top-tier equipment procurement, installation, and O&amp;M care.</p>
                            </div>
                        </div>
                    </div>
                </div>
                <div class="prosess-call testimonial-main zoom_in">
                    <a href="../service.html" class="button mt-0">
                        <span class="btn-text">Explore All Services</span>
                        <img src="../assets/images/hero/btn-image.svg" alt="Explore Solar Services">
                    </a>
                    <a href="tel:+919156171235" class="data-call-proses">
                        <div class="prosess-image">
                            <img src="../assets/images/prosess/call-icon.svg" alt="call">
                        </div>
                        <div class="prosess-call-detail">
                            <p class="prog-main">Talk To Us</p>
                            <p class="mailup">+91 9156171235</p>
                        </div>
                    </a>
                </div>
            </div>
        </div>
        <!-- ========================= [ Why Choose Section Exit ] ========================= -->
        <!-- ========================= [ Our Success Section Start ] ========================= -->
        <div class="success-data" style="margin-top: 20px;">
            <div class="container">
                <div class="success-detail fade_down">
                    <div class="box-data-design">
                        <div class="dot-data"></div>
                        <p class="title-font">Our Success</p>
                    </div>
                    <h2 class="title-about">
                        Portfolio of <span>Solar Success</span>
                    </h2>
                </div>
            </div>
            <div class="design-slick-succes-main">
                <div>
                    <div class="success-data-design">
                        <div class="image-data-succes">
                            <img src="../assets/IMG_20260220_142302.jpg" alt="10.00 kWp Residential Solar — Pune">
                            <div class="overlay-succes">
                                <p class="sucess-title">10.00 kWp Residential Solar — Pune</p>
                                <p class="success-desc">On-Grid Rooftop solar system generating 14,000 units/year with annual savings of ₹1.1+ Lakhs for residential owner.</p>
                                <div class="data-sucess">
                                    <a href="../projects.html" class="button mt-0">
                                            <span class="btn-text">View Projects</span>
                                            <img src="../assets/images/hero/btn-image.svg" alt="View Solar Projects">
                                        </a>
                                </div>
                            </div>
                        </div>
                    </div>
                </div>
                <div>
                    <div class="success-data-design">
                        <div class="image-data-succes">
                            <img src="../assets/IMG_20230724_103917.jpg" alt="50.00 kWp Commercial Solar — Mumbai">
                            <div class="overlay-succes">
                                <p class="sucess-title">50.00 kWp Commercial Solar — Mumbai</p>
                                <p class="success-desc">Commercial On-Grid system generating 70,000 units/year with annual electricity savings of ₹5.5+ Lakhs.</p>
                                <div class="data-sucess">
                                    <a href="../projects.html" class="button mt-0">
                                            <span class="btn-text">View Projects</span>
                                            <img src="../assets/images/hero/btn-image.svg" alt="View Solar Projects">
                                        </a>
                                </div>
                            </div>
                        </div>
                    </div>
                </div>
                <div>
                    <div class="success-data-design">
                        <div class="image-data-succes">
                            <img src="../assets/IMG_20230724_103658.jpg" alt="100.00 kWp Industrial Solar — Chakan">
                            <div class="overlay-succes">
                                <p class="sucess-title">100.00 kWp Industrial Solar — Chakan</p>
                                <p class="success-desc">Industrial manufacturing plant installation generating 1,40,000 units/year with annual savings of ₹11+ Lakhs.</p>
                                <div class="data-sucess">
                                    <a href="../projects.html" class="button mt-0">
                                            <span class="btn-text">View Projects</span>
                                            <img src="../assets/images/hero/btn-image.svg" alt="View Solar Projects">
                                        </a>
                                </div>
                            </div>
                        </div>
                    </div>
                </div>
                <div>
                    <div class="success-data-design">
                        <div class="image-data-succes">
                            <img src="../assets/imagess/DSC00002.JPG" alt="30.00 kWp Institutional Solar — Satara">
                            <div class="overlay-succes">
                                <p class="sucess-title">30.00 kWp Institutional Solar — Satara</p>
                                <p class="success-desc">Institutional On-Grid setup generating 42,000 units/year with annual savings of ₹3.2+ Lakhs for educational facility.</p>
                                <div class="data-sucess">
                                    <a href="../projects.html" class="button mt-0">
                                            <span class="btn-text">View Projects</span>
                                            <img src="../assets/images/hero/btn-image.svg" alt="View Solar Projects">
                                        </a>
                                </div>
                            </div>
                        </div>
                    </div>
                </div>
                <div>
                    <div class="success-data-design">
                        <div class="image-data-succes">
                            <img src="../assets/IMG_20230811_151243.jpg" alt="250.00 kWp Industrial Plant — Kolhapur">
                            <div class="overlay-succes">
                                <p class="sucess-title">250.00 kWp Industrial Plant — Kolhapur</p>
                                <p class="success-desc">Large factory On-Grid solar plant generating 3,50,000 units/year with annual savings of ₹28+ Lakhs.</p>
                                <div class="data-sucess">
                                    <a href="../projects.html" class="button mt-0">
                                            <span class="btn-text">View Projects</span>
                                            <img src="../assets/images/hero/btn-image.svg" alt="View Solar Projects">
                                        </a>
                                </div>
                            </div>
                        </div>
                    </div>
                </div>
            </div>
        </div>
        <!-- ========================= [ Our Success Section Exit ] ========================= -->
        <!-- ========================= [ Testimonial Section Start ] ========================= -->
        <div class="about-data testimonial" id="testimonial">
            <div class="container">
                <div class="success-detail fade_down">
                    <div class="box-data-design">
                        <div class="dot-data"></div>
                        <p class="title-font">Our Testimonials</p>
                    </div>
                    <h2 class="title-about">
                        Our Customers Give <span>Love Feedback</span>
                    </h2>
                </div>
                <div class="testimonial-main">
                    <div class="row">
                        <div class="col-xl-4 col-lg-4 col-md-4 col-12">
                            <div class="image-testimonail-slide zoom_in">
                                <div>
                                    <div class="image-data-test">
                                        <img src="../assets/IMG_20230715_124139.jpg" alt="Client Testimonial">
                                    </div>
                                </div>
                                <div>
                                    <div class="image-data-test">
                                        <img src="../assets/IMG_20230715_124139.jpg" alt="Client Testimonial">
                                    </div>
                                </div>
                                <div>
                                    <div class="image-data-test">
                                        <img src="../assets/IMG_20230715_124139.jpg" alt="Client Testimonial">
                                    </div>
                                </div>
                                <div>
                                    <div class="image-data-test">
                                        <img src="../assets/IMG_20230715_124139.jpg" alt="Client Testimonial">
                                    </div>
                                </div>
                                <div>
                                    <div class="image-data-test">
                                        <img src="../assets/IMG_20230715_124139.jpg" alt="Client Testimonial">
                                    </div>
                                </div>
                            </div>
                        </div>
                        <div class="col-xl-8 col-lg-8 col-md-8 col-12">
                            <div class="client-says zoom_in">
                                <div class="testimonial-detail ">
                                    <div>
                                        <div class="main-testimonail-data">
                                            <div class="star-data">
                                                <img src="../assets/images/testimonial/star.svg" alt="star">
                                                <img src="../assets/images/testimonial/star.svg" alt="star">
                                                <img src="../assets/images/testimonial/star.svg" alt="star">
                                                <img src="../assets/images/testimonial/star.svg" alt="star">
                                                <img src="../assets/images/testimonial/star.svg" alt="star">
                                            </div>
                                            <p class="client-title">Smooth and Hassle-Free Process!</p>
                                            <p class="client-desc">“The solar panel installation process was smooth and hassle-free. The team was very professional and took care of everything.”
                                            </p>
                                            <div class="message-data">
                                                <img src="../assets/images/testimonial/messge.svg" alt="message">
                                                <p class="message-title">Sophia Jennifer</p>
                                            </div>
                                        </div>
                                    </div>
                                    <div>
                                        <div class="main-testimonail-data">
                                            <div class="star-data">
                                                <img src="../assets/images/testimonial/star.svg" alt="star">
                                                <img src="../assets/images/testimonial/star.svg" alt="star">
                                                <img src="../assets/images/testimonial/star.svg" alt="star">
                                                <img src="../assets/images/testimonial/star.svg" alt="star">
                                                <img src="../assets/images/testimonial/star.svg" alt="star">
                                            </div>
                                            <p class="client-title">Seamless Solar Installation Experience!</p>
                                            <p class="client-desc">“From the very first consultation to the final setup, everything was perfectly managed. The entire process was smooth and completely stress-free!”</p>
                                            <div class="message-data">
                                                <img src="../assets/images/testimonial/messge.svg" alt="message">
                                                <p class="message-title">Rahul Mehta</p>
                                            </div>
                                        </div>
                                    </div>
                                    <div>
                                        <div class="main-testimonail-data">
                                            <div class="star-data">
                                                <img src="../assets/images/testimonial/star.svg" alt="star">
                                                <img src="../assets/images/testimonial/star.svg" alt="star">
                                                <img src="../assets/images/testimonial/star.svg" alt="star">
                                                <img src="../assets/images/testimonial/star.svg" alt="star">
                                                <img src="../assets/images/testimonial/star.svg" alt="star">
                                            </div>
                                            <p class="client-title">Quick, Clean &amp; Stress-Free Setup!</p>
                                            <p class="client-desc">“The team was super professional and made the solar installation process so easy for us. No mess, no hassle – just clean energy!”
                                            </p>
                                            <div class="message-data">
                                                <img src="../assets/images/testimonial/messge.svg" alt="message">
                                                <p class="message-title">Priya Shah</p>
                                            </div>
                                        </div>
                                    </div>
                                    <div>
                                        <div class="main-testimonail-data">
                                            <div class="star-data">
                                                <img src="../assets/images/testimonial/star.svg" alt="star">
                                                <img src="../assets/images/testimonial/star.svg" alt="star">
                                                <img src="../assets/images/testimonial/star.svg" alt="star">
                                                <img src="../assets/images/testimonial/star.svg" alt="star">
                                                <img src="../assets/images/testimonial/star.svg" alt="star">
                                            </div>
                                            <p class="client-title">Easy Solar Journey, Start to Finish!</p>
                                            <p class="client-desc">“I was amazed by how efficiently everything was handled. They guided us at every step, making the switch to solar effortless.”
                                            </p>
                                            <div class="message-data">
                                                <img src="../assets/images/testimonial/messge.svg" alt="message">
                                                <p class="message-title">Nilesh Patel</p>
                                            </div>
                                        </div>
                                    </div>
                                    <div>
                                        <div class="main-testimonail-data">
                                            <div class="star-data">
                                                <img src="../assets/images/testimonial/star.svg" alt="star">
                                                <img src="../assets/images/testimonial/star.svg" alt="star">
                                                <img src="../assets/images/testimonial/star.svg" alt="star">
                                                <img src="../assets/images/testimonial/star.svg" alt="star">
                                                <img src="../assets/images/testimonial/star.svg" alt="star">
                                            </div>
                                            <p class="client-title">Smooth Transition to Solar Energy!</p>
                                            <p class="client-desc">“The service was beyond expectations. From paperwork to installation, everything went like clockwork and effortless.”
                                            </p>
                                            <div class="message-data">
                                                <img src="../assets/images/testimonial/messge.svg" alt="message">
                                                <p class="message-title">Anjali Desai</p>
                                            </div>
                                        </div>
                                    </div>
                                </div>
                            </div>
                        </div>
                    </div>
                </div>
            </div>
        </div>
        <!-- ========================= [ Testimonial Section Exit ] ========================= -->
        <!-- ========================= [ Working Process Section Start ] ========================= -->
        <div class="work-data about-data">
            <div class="container">
                <div class="success-detail fade_down">
                    <div class="box-data-design">
                        <div class="dot-data"></div>
                        <p class="title-font">Our Working Process</p>
                    </div>
                    <h2 class="title-about">
                        {loc['process_h2']}
                    </h2>
                </div>
                <div class="testimonial-main prosess-main-data row">
                    <div class="col-xl-3 col-lg-6 col-md-6 col-sm-6">
                        <div class="work-detail zoom_in">
                            <div class="image-prosess">
                                <img src="../assets/IMG_20230724_103917.jpg" alt="Site Assessment & Audit in {loc['name']}">
                            </div>
                            <div class="proses-detail">
                                <div class="number-proses">
                                    01
                                </div>
                                <p class="title-proses">Site Assessment &amp; Audit</p>
                                <p class="prosess-desc">Comprehensive evaluation of your roof, electrical load, shading, and energy consumption profile.</p>
                            </div>
                        </div>
                    </div>
                    <div class="col-xl-3 col-lg-6 col-md-6 col-sm-6">
                        <div class="work-detail zoom_in">
                            <div class="image-prosess">
                                <img src="../assets/IMG_20230724_103658.jpg" alt="Solar System Engineering & Design">
                            </div>
                            <div class="proses-detail">
                                <div class="number-proses">
                                    02
                                </div>
                                <p class="title-proses">Engineering &amp; Design</p>
                                <p class="prosess-desc">Custom CAD engineering, shadow analysis, and component selection for maximum energy yield.</p>
                            </div>
                        </div>
                    </div>
                    <div class="col-xl-3 col-lg-6 col-md-6 col-sm-6">
                        <div class="work-detail zoom_in">
                            <div class="image-prosess">
                                <img src="../assets/IMG_20240113_151339.jpg" alt="Solar Panel Installation & Net Metering">
                            </div>
                            <div class="proses-detail">
                                <div class="number-proses">
                                    03
                                </div>
                                <p class="title-proses">Installation &amp; Net Metering</p>
                                <p class="prosess-desc">Safe, professional installation and liaisoning with MSEDCL/discoms for fast net meter activation.</p>
                            </div>
                        </div>
                    </div>
                    <div class="col-xl-3 col-lg-6 col-md-6 col-sm-6">
                        <div class="work-detail zoom_in">
                            <div class="image-prosess">
                                <img src="../assets/IMG_20240410_180951.jpg" alt="Solar Testing, Commissioning & O&M">
                            </div>
                            <div class="proses-detail">
                                <div class="number-proses">
                                    04
                                </div>
                                <p class="title-proses">Commissioning &amp; O&amp;M</p>
                                <p class="prosess-desc">Comprehensive testing, plant handover, and ongoing monitoring with scheduled preventive maintenance.</p>
                            </div>
                        </div>
                    </div>
                </div>
                <div class="prosess-call testimonial-main zoom_in">
                    <a href="../service.html" class="button mt-0 ">
                            <span class="btn-text">Explore All Services</span>
                            <img src="../assets/images/hero/btn-image.svg" alt="Explore Solar Services">
                        </a>
                    <a href="tel:+919156171235" class="data-call-proses ">
                        <div class="prosess-image">
                            <img src="../assets/images/prosess/call-icon.svg" alt="call">
                        </div>
                        <div class="prosess-call-detail">
                            <p class="prog-main">Talk To Us</p>
                            <p class="mailup">+91 9156171235</p>
                        </div>
                    </a>
                </div>
            </div>
        </div>
        <!-- ========================= [ Working Process Section Exit ] ========================= -->

        <!-- ========================= [ Solar Calculator Section Start ] ========================= -->
        <section class="solar-calculator-section" id="solar-calculator">
            <div class="container">
                <div class="solar-calculator-container">
                    <!-- Section Header -->
                    <div class="solar-calc-header">
                        <div class="solar-calc-badge">
                            <span class="dot"></span>
                            <span>Calculate Your Solar ROI</span>
                        </div>
                        <h2 class="solar-calc-title">
                            Solar Savings <span>Calculator — {loc['name']}</span>
                        </h2>
                        <p class="solar-calc-subtitle">
                            Estimate your recommended solar plant size, annual electricity bill savings, subsidy eligibility under PM Surya Ghar Yojana, and net investment payback in seconds.
                        </p>
                    </div>

                    <!-- Calculator Input Card -->
                    <div class="solar-calc-card">
                        <!-- STEP 1: Method Selection -->
                        <div class="solar-step-block">
                            <div class="solar-step-indicator">
                                <span class="solar-step-num">1</span>
                                <span>STEP ONE</span>
                            </div>
                            <h3 class="solar-step-heading">How would you like to calculate?</h3>
                            
                            <div class="solar-method-grid">
                                <div class="solar-method-card active" data-method="bill">
                                    <div class="solar-method-icon">
                                        <i class="ri-money-rupee-circle-fill"></i>
                                    </div>
                                    <h4 class="solar-method-title">Monthly Bill</h4>
                                    <p class="solar-method-desc">Enter your average monthly electricity bill amount</p>
                                </div>
                                <div class="solar-method-card" data-method="units">
                                    <div class="solar-method-icon">
                                        <i class="ri-flashlight-fill"></i>
                                    </div>
                                    <h4 class="solar-method-title">Monthly Units</h4>
                                    <p class="solar-method-desc">Enter electricity consumption in kWh</p>
                                </div>
                                <div class="solar-method-card" data-method="area">
                                    <div class="solar-method-icon">
                                        <i class="ri-home-4-fill"></i>
                                    </div>
                                    <h4 class="solar-method-title">Roof Area</h4>
                                    <p class="solar-method-desc">Enter your available rooftop area in sq.ft</p>
                                </div>
                            </div>

                            <!-- Dynamic Input Container -->
                            <div class="solar-input-container">
                                <!-- Option 1: Monthly Bill -->
                                <div class="solar-input-wrap" id="solarInputBillWrap">
                                    <label class="solar-input-label" for="solarBillInput">
                                        <i class="ri-bill-line"></i>
                                        <span>Average Monthly Electricity Bill</span>
                                    </label>
                                    <div class="solar-field-wrapper">
                                        <span class="solar-field-prefix">₹</span>
                                        <input type="number" id="solarBillInput" class="solar-field-input" placeholder="e.g. 5000" min="1" step="1" value="5000">
                                        <span class="solar-field-suffix">/ month</span>
                                    </div>
                                </div>

                                <!-- Option 2: Monthly Units -->
                                <div class="solar-input-wrap" id="solarInputUnitsWrap" style="display: none;">
                                    <label class="solar-input-label" for="solarUnitsInput">
                                        <i class="ri-speed-up-line"></i>
                                        <span>Monthly Electricity Consumption</span>
                                    </label>
                                    <div class="solar-field-wrapper">
                                        <span class="solar-field-prefix"><i class="ri-flashlight-line"></i></span>
                                        <input type="number" id="solarUnitsInput" class="solar-field-input" placeholder="e.g. 450" min="1" step="1">
                                        <span class="solar-field-suffix">kWh / month</span>
                                    </div>
                                </div>

                                <!-- Option 3: Roof Area -->
                                <div class="solar-input-wrap" id="solarInputAreaWrap" style="display: none;">
                                    <label class="solar-input-label" for="solarAreaInput">
                                        <i class="ri-layout-grid-line"></i>
                                        <span>Available Shadow-Free Rooftop Area</span>
                                    </label>
                                    <div class="solar-field-wrapper">
                                        <span class="solar-field-prefix"><i class="ri-home-gear-line"></i></span>
                                        <input type="number" id="solarAreaInput" class="solar-field-input" placeholder="e.g. 800" min="50" step="10">
                                        <span class="solar-field-suffix">sq.ft</span>
                                    </div>
                                </div>
                            </div>
                        </div>

                        <!-- STEP 2: Location & Customer Category -->
                        <div class="solar-step-block">
                            <div class="solar-step-indicator">
                                <span class="solar-step-num">2</span>
                                <span>STEP TWO</span>
                            </div>
                            <h3 class="solar-step-heading">Your Location &amp; Customer Type</h3>

                            <div class="solar-dropdown-grid">
                                <div class="solar-select-group">
                                    <label class="solar-input-label">
                                        <i class="ri-map-pin-line"></i>
                                        <span>State / Union Territory</span>
                                    </label>
                                    <div class="solar-select-wrapper">
                                        <select id="solarStateSelect" class="solar-select">
                                            <option value="Maharashtra" selected>Maharashtra</option>
                                        </select>
                                        <i class="ri-arrow-down-s-line solar-select-arrow"></i>
                                    </div>
                                </div>

                                <div class="solar-select-group">
                                    <label class="solar-input-label">
                                        <i class="ri-building-line"></i>
                                        <span>City</span>
                                    </label>
                                    <div class="solar-select-wrapper">
                                        <select id="solarCitySelect" class="solar-select">
                                            <option value="{loc['calc_city']}" selected>{loc['calc_city']}</option>
                                        </select>
                                        <i class="ri-arrow-down-s-line solar-select-arrow"></i>
                                    </div>
                                </div>

                                <div class="solar-select-group" style="grid-column: 1 / -1;">
                                    <label class="solar-input-label">
                                        <i class="ri-user-star-line"></i>
                                        <span>Customer Category</span>
                                    </label>
                                    <div class="solar-select-wrapper">
                                        <select id="solarCategorySelect" class="solar-select">
                                            <option value="Residential" selected>Residential (Individual Home)</option>
                                            <option value="Housing Society">Housing Society (Apartments / GHS / RWA)</option>
                                            <option value="Commercial">Commercial (Offices, Malls, Retail, Hospitals)</option>
                                            <option value="Industrial">Industrial (Factories, Warehouses, Plants)</option>
                                            <option value="Other">Institutional &amp; Ground Mounted</option>
                                        </select>
                                        <i class="ri-arrow-down-s-line solar-select-arrow"></i>
                                    </div>
                                </div>
                            </div>
                        </div>

                        <!-- STEP 3: Electricity Unit Cost (Tariff) -->
                        <div class="solar-step-block">
                            <div class="solar-step-indicator">
                                <span class="solar-step-num">3</span>
                                <span>STEP THREE</span>
                            </div>
                            <h3 class="solar-step-heading">Your Electricity Unit Cost</h3>

                            <div class="solar-tariff-header">
                                <div class="solar-tariff-display">
                                    <span class="solar-tariff-val" id="solarTariffVal">₹8.50</span>
                                    <span class="solar-tariff-sub">per kWh (unit)</span>
                                </div>
                                <div class="solar-tariff-direct-input">
                                    <span>₹</span>
                                    <input type="number" id="solarTariffInput" value="8.50" min="1" max="30" step="0.10">
                                </div>
                            </div>

                            <div class="solar-slider-wrap">
                                <input type="range" id="solarTariffSlider" class="solar-range-slider" min="1" max="25" step="0.25" value="8.50">
                                <div class="solar-slider-ticks">
                                    <span data-val="1">₹1</span>
                                    <span data-val="8">₹8</span>
                                    <span data-val="14">₹14</span>
                                    <span data-val="20">₹20</span>
                                    <span data-val="25">₹25</span>
                                </div>
                            </div>

                            <div class="solar-info-note">
                                <i class="ri-lightbulb-line"></i>
                                <span>Select your state to auto-fill the average utility tariff rate (e.g. MSEDCL for Maharashtra). You can adjust it manually anytime.</span>
                            </div>

                            <!-- Validation Message -->
                            <div class="solar-error-banner" id="solarErrorBanner">
                                <i class="ri-error-warning-fill"></i>
                                <span id="solarErrorText">Please review the highlighted fields.</span>
                            </div>
                        </div>

                        <!-- Calculate Action -->
                        <div class="solar-action-footer">
                            <button type="button" class="solar-calculate-btn" id="solarCalculateBtn">
                                <i class="ri-calculator-line"></i>
                                <span>Calculate My Solar Savings</span>
                                <i class="ri-arrow-right-line"></i>
                            </button>
                        </div>
                    </div>

                    <!-- ==========================================================================
                         CALCULATED SOLAR REPORT CONTAINER
                         ========================================================================== -->
                    <div class="solar-report-container" id="solarReportContainer">
                        <!-- Report Header -->
                        <div class="solar-report-header">
                            <div class="solar-report-location-badge" id="solarReportLocBadge">
                                <i class="ri-map-pin-2-fill"></i>
                                <span>{loc['region']}</span>
                            </div>
                            <h3 class="solar-report-title">Your Solar Savings Report</h3>
                            <p class="solar-report-subtitle">Based on your inputs — engineered estimations for ConfiEra Tier-1 Solar PV</p>
                        </div>

                        <!-- Actions Bar -->
                        <div class="solar-report-actions">
                            <span class="solar-action-tag">Share &amp; Export:</span>
                            <button type="button" class="solar-share-btn btn-wa" id="solarShareWa" title="Share via WhatsApp">
                                <i class="ri-whatsapp-fill"></i>
                                <span>WhatsApp</span>
                            </button>
                            <button type="button" class="solar-share-btn btn-email" id="solarShareEmail" title="Send Report via Email">
                                <i class="ri-mail-fill"></i>
                                <span>Email</span>
                            </button>
                            <button type="button" class="solar-share-btn btn-print" id="solarSharePrint" title="Print or Save PDF">
                                <i class="ri-printer-fill"></i>
                                <span>Download PDF / Print</span>
                            </button>
                        </div>

                        <!-- Hero Plant Banner -->
                        <div class="solar-plant-hero">
                            <div class="solar-plant-left">
                                <span class="solar-plant-label">Recommended Solar Plant Size</span>
                                <div class="solar-plant-size" id="solarPlantSize">3.30 <span>kWp</span></div>
                                <span class="solar-plant-note" id="solarPlantSizeNote">Based on your monthly electricity bill</span>
                            </div>
                            <div class="solar-plant-right">
                                <div class="solar-plant-pill">
                                    <div class="solar-pill-label">Daily Generation</div>
                                    <div class="solar-pill-value" id="solarDailyGen">13.2 kWh</div>
                                </div>
                                <div class="solar-plant-pill">
                                    <div class="solar-pill-label">Peak Sun Hours</div>
                                    <div class="solar-pill-value" id="solarSunHours">5.0 hrs/day</div>
                                </div>
                            </div>
                        </div>

                        <!-- Section 1: Electricity Generation -->
                        <div class="solar-report-section">
                            <div class="solar-section-title">
                                <i class="ri-flashlight-line"></i>
                                <span>Electricity Generation</span>
                            </div>
                            <div class="solar-report-card">
                                <div class="solar-card-inner-title">
                                    <i class="ri-checkbox-circle-line"></i>
                                    <span>Total Clean Energy Produced by Your Solar Plant</span>
                                </div>
                                <div class="solar-metrics-3col">
                                    <div class="solar-metric-col">
                                        <div class="solar-metric-tag">Monthly</div>
                                        <div class="solar-metric-value" id="solarGenMonthly">396 kWh</div>
                                        <div class="solar-metric-sub">per month</div>
                                    </div>
                                    <div class="solar-metric-col">
                                        <div class="solar-metric-tag">Annual</div>
                                        <div class="solar-metric-value" id="solarGenAnnual">4,752 kWh</div>
                                        <div class="solar-metric-sub">per year</div>
                                    </div>
                                    <div class="solar-metric-col">
                                        <div class="solar-metric-tag">25-Year</div>
                                        <div class="solar-metric-value" id="solarGen25Yr">1,08,820 kWh</div>
                                        <div class="solar-metric-sub">lifetime generation</div>
                                    </div>
                                </div>
                            </div>
                        </div>

                        <!-- Section 2: Financial Savings -->
                        <div class="solar-report-section">
                            <div class="solar-section-title">
                                <i class="ri-money-rupee-circle-line"></i>
                                <span>Financial Savings</span>
                            </div>
                            <div class="solar-report-card">
                                <div class="solar-card-inner-title">
                                    <i class="ri-wallet-3-line"></i>
                                    <span>Electricity Bill Savings <span id="solarSavingsRateNote" style="font-weight:600; color:#5C7065;">(at ₹8.50/kWh)</span></span>
                                </div>
                                <div class="solar-metrics-3col">
                                    <div class="solar-metric-col">
                                        <div class="solar-metric-tag">Monthly</div>
                                        <div class="solar-metric-value" id="solarSaveMonthly" style="color:#2E7D32;">₹3,366</div>
                                        <div class="solar-metric-sub">per month</div>
                                    </div>
                                    <div class="solar-metric-col">
                                        <div class="solar-metric-tag">Annual</div>
                                        <div class="solar-metric-value" id="solarSaveAnnual" style="color:#2E7D32;">₹40,392</div>
                                        <div class="solar-metric-sub">per year</div>
                                    </div>
                                    <div class="solar-metric-col">
                                        <div class="solar-metric-tag">25-Year</div>
                                        <div class="solar-metric-value" id="solarSave25Yr" style="color:#2E7D32;">₹11.10 L</div>
                                        <div class="solar-metric-sub">lifetime savings</div>
                                    </div>
                                </div>
                            </div>
                        </div>

                        <!-- Section 3: System Cost & Subsidy -->
                        <div class="solar-report-section">
                            <div class="solar-section-title">
                                <i class="ri-pie-chart-line"></i>
                                <span>System Cost &amp; Subsidy</span>
                            </div>
                            <div class="solar-report-card">
                                <div class="solar-cost-table">
                                    <div class="solar-cost-row" id="solarCostRow">
                                        <span>Estimated System Turnkey Cost</span>
                                        <span class="solar-cost-val">₹1.78 L</span>
                                    </div>
                                    <div class="solar-cost-row" id="solarSubsidyRow">
                                        <span>Estimated Subsidy (PM Surya Ghar CFA)</span>
                                        <span class="solar-cost-val" style="color:#2E7D32;">- ₹78,000</span>
                                    </div>
                                    <div class="solar-cost-row total-row">
                                        <span>Your Estimated Net Investment</span>
                                        <span class="solar-cost-val" id="solarNetCost">₹1.00 L</span>
                                    </div>
                                </div>

                                <div class="solar-2cards-grid">
                                    <div class="solar-highlight-card">
                                        <span class="solar-hl-icon">⏱️</span>
                                        <div class="solar-hl-val" id="solarPayback">2.5 Yrs</div>
                                        <div class="solar-hl-label">Simple Payback Period</div>
                                    </div>
                                    <div class="solar-highlight-card">
                                        <span class="solar-hl-icon">📈</span>
                                        <div class="solar-hl-val" id="solarRoi">40.4%</div>
                                        <div class="solar-hl-label">Annual Return on Investment</div>
                                    </div>
                                </div>
                            </div>
                        </div>

                        <!-- Section 4: Environmental & Space Requirements -->
                        <div class="solar-report-section">
                            <div class="solar-section-title">
                                <i class="ri-earth-line"></i>
                                <span>Environmental Impact &amp; Roof Requirement</span>
                            </div>
                            <div class="solar-env-grid">
                                <div class="solar-env-box">
                                    <div class="solar-env-icon">🌱</div>
                                    <div class="solar-env-data">
                                        <span class="solar-env-val" id="solarEnvCo2">89.2 T</span>
                                        <span class="solar-env-desc">CO₂ Emissions Mitigated (25 yrs)</span>
                                    </div>
                                </div>
                                <div class="solar-env-box">
                                    <div class="solar-env-icon">🌳</div>
                                    <div class="solar-env-data">
                                        <span class="solar-env-val" id="solarEnvTrees">143</span>
                                        <span class="solar-env-desc">Trees Planted Equivalent</span>
                                    </div>
                                </div>
                                <div class="solar-env-box">
                                    <div class="solar-env-icon">🏠</div>
                                    <div class="solar-env-data">
                                        <span class="solar-env-val" id="solarEnvRoof">238 sq.ft</span>
                                        <span class="solar-env-desc">Estimated Roof Area Required</span>
                                    </div>
                                </div>
                            </div>
                        </div>

                        <!-- Disclaimer -->
                        <div class="solar-disclaimer">
                            <i class="ri-information-fill"></i>
                            <div>
                                <strong>Technical &amp; Commercial Note:</strong> Computations are indicative and based on Tier-1 550W modules with 80% Performance Ratio. Generation and financial returns may vary slightly depending on actual solar irradiation, orientation, shading, and DISCOM tariff revisions. Subsidy benefits follow PM Surya Ghar Muft Bijli Yojana norms for eligible residential consumers.
                            </div>
                        </div>

                        <!-- LEAD INFORMATION CAPTURE FORM -->
                        <div class="solar-lead-form-box">
                            <div class="solar-lead-header">
                                <div class="solar-lead-badge">
                                    <i class="ri-file-shield-2-fill"></i>
                                    <span>Official Proposal &amp; Free Site Survey</span>
                                </div>
                                <h4 class="solar-lead-title">Get Your Detailed Solar Report for {loc['name']}</h4>
                                <p class="solar-lead-desc">
                                    Enter your contact information to receive your tailored engineering report, 3D shadow analysis, and connect directly with a ConfiEra solar specialist.
                                </p>
                            </div>

                            <form class="solar-lead-form" id="solarLeadForm" novalidate>
                                <div class="solar-lead-inputs-grid">
                                    <div class="solar-lead-input-group">
                                        <i class="ri-user-3-line solar-lead-icon"></i>
                                        <input type="text" id="solarLeadName" class="solar-lead-input" placeholder="Your Full Name *" required autocomplete="name">
                                        <div class="solar-lead-error" id="solarLeadNameErr">Please enter your name.</div>
                                    </div>
                                    <div class="solar-lead-input-group">
                                        <i class="ri-phone-line solar-lead-icon"></i>
                                        <input type="tel" id="solarLeadPhone" class="solar-lead-input" placeholder="Mobile Number *" required autocomplete="tel" maxlength="15">
                                        <div class="solar-lead-error" id="solarLeadPhoneErr">Please enter a valid 10-digit number.</div>
                                    </div>
                                    <div class="solar-lead-input-group">
                                        <i class="ri-mail-line solar-lead-icon"></i>
                                        <input type="email" id="solarLeadEmail" class="solar-lead-input" placeholder="Email Address (Optional)" autocomplete="email">
                                    </div>
                                </div>

                                <button type="submit" class="solar-lead-submit-btn" id="solarLeadSubmitBtn">
                                    <i class="ri-send-plane-fill"></i>
                                    <span id="solarLeadSubmitText">Get My Solar Report &rarr;</span>
                                </button>

                                <div class="solar-lead-api-error" id="solarLeadApiError">
                                    Unable to submit your details right now. Please try again.
                                </div>
                            </form>

                            <!-- Lead Success Confirmation -->
                            <div class="solar-lead-success" id="solarLeadSuccess">
                                <i class="ri-checkbox-circle-fill"></i>
                                <h4>Thank You!</h4>
                                <p>Your solar savings estimate and inquiry have been submitted successfully. Our engineering team will contact you shortly to review your rooftop specifics and provide a customized proposal.</p>
                            </div>
                        </div>
                    </div>
                </div>
            </div>
        </section>
        <!-- ========================= [ Solar Calculator Section Exit ] ========================= -->

        <!-- ========================= [ FAQ Section Start ] ========================= -->
        <div class="faq-setarted work-data about-data faq-home-sec">
            <div class="container">
                <div class="fact-data fade_down">
                    <div class="box-data-design">
                        <div class="dot-data"></div>
                        <p class="title-font">FAQs</p>
                    </div>
                </div>
                <div class="falq-all row">
                    <div class="col-xl-5 col-lg-5 col-md-12">
                        <h2 class="title-about data-flow  fade_down">
                            {loc['faq_h2']}
                        </h2>
                    </div>
                    <div class="col-xl-7 col-lg-7 col-md-12">
                        <div class="faq-container">
{faqs_block}
                        </div>
                    </div>
                </div>
            </div>
        </div>
        <!-- ========================= [ FAQ Section Exit ] ========================= -->
{loc_directory}
        <!-- ========================= [ Footer Section Start ] ========================= -->
        <div class="footer" id="footer">
            <div class="container">
                <div class="footer-appointment-data zoom_in">
                    <div class="row align-items-center footer-top">
                        <div class="col-lg-6 col-md-12">
                            <div class="data-footer-left-appoint">
                                <p class="left-apooitn">Make an Appointment</p>
                                <h3 class="last-title"><span>Looking For Experts</span> in <span class="dotter">Solar Energy?</span>
                                </h3>
                                <p class="last-desc">
                                    Discover how ConfiEra PowerTech can eliminate power confusion and engineer the perfect solar solution for your property in {loc['name']}.
                                </p>
                                <a href="tel:+919156171235" class="last-btn">
                                        <img src="../assets/images/footer/call.png" alt="call">
                                        <div class="tele-data">
                                            <span>Talk To Us</span>
                                            <p>+91 9156171235</p>
                                        </div>
                                    </a>
                            </div>
                        </div>
                        <div class="col-lg-6 col-md-12">
                            <div class="last-image-data">
                                <img src="../assets/imagess/DSC00008.JPG" alt="Solar EPC plant by ConfiEra PowerTech Solutions">
                            </div>
                        </div>
                    </div>
                </div>
                <div class="footer-main justify-content-between align-items-start row">
                    <div class="col-xl-4 col-lg-6 col-md-6 col-sm-12">
                        <div class="left-main-footer">
                            <a href="../index.html" class="logo-data">
                                    <img src="../assets/confiera-powertech-full-logo.png" alt="ConfiEra PowerTech Solutions Pvt Ltd">
                                </a>
                            <p class="main-footer-desc">ConfiEra PowerTech Solutions Pvt Ltd is a premier solar EPC and engineering company based in Pune, Maharashtra. Confidence in Every Unit of Power.</p>
                            <p class="social-footer">Social Media</p>
                            <div class="footer-social">
                                <a href="https://www.linkedin.com/company/122023959/admin/dashboard/" target="_blank" class="social-data-footer" title="LinkedIn">
                                        <i class="ri-linkedin-fill"></i>
                                    </a>
                                <a href="https://www.instagram.com/confierapowertech/" target="_blank" class="social-data-footer" title="Instagram">
                                        <i class="ri-instagram-line"></i>
                                    </a>
                                <a href="https://www.facebook.com/profile.php?id=61589742416932" target="_blank" class="social-data-footer" title="Facebook">
                                        <i class="ri-facebook-fill"></i>
                                    </a>
                                <a href="https://www.youtube.com/@ConfiEraPowerTech" target="_blank" class="social-data-footer" title="YouTube">
                                        <i class="ri-youtube-fill"></i>
                                    </a>
                                <a href="https://wa.me/919156171235" target="_blank" class="social-data-footer" title="WhatsApp">
                                        <i class="ri-whatsapp-line"></i>
                                    </a>
                            </div>
                        </div>
                    </div>
                    <div class="col-xl-4 col-lg-4 col-md-6 col-sm-12">
                        <div class="row data-center-footer">
                            <div class="col-xl-6 col-lg-6 col-md-6 col-sm-6 data-sponch-footer">
                                <div class="line-footer-center">
                                    <p class="center-footer-title">Services</p>
                                    <ul class="footer-ul">
                                        <li class="footer-li">
                                            <a href="../service-residential.html">Residential &amp; Society Solar</a>
                                        </li>
                                        <li class="footer-li">
                                            <a href="../service-commercial.html">Commercial Solar</a>
                                        </li>
                                        <li class="footer-li">
                                            <a href="../service-industrial.html">Industrial Solar</a>
                                        </li>
                                        <li class="footer-li">
                                            <a href="../service-institutional.html">Institutional Solar</a>
                                        </li>
                                        <li class="footer-li">
                                            <a href="../service-ground-mounted.html">Ground-Mounted Solar</a>
                                        </li>
                                        <li class="footer-li">
                                            <a href="../service-om-amc.html">Solar O&amp;M / AMC</a>
                                        </li>
                                    </ul>
                                </div>
                            </div>
                            <div class="col-xl-6 col-lg-6 col-md-6 col-sm-6 data-sponch-footer">
                                <div class="line-footer-center">
                                    <p class="center-footer-title">Quick Links</p>
                                    <ul class="footer-ul">
                                        <li class="footer-li">
                                            <a href="../about.html">About Us</a>
                                        </li>
                                        <li class="footer-li">
                                            <a href="../service.html">Services</a>
                                        </li>
                                        <li class="footer-li">
                                            <a href="../projects.html">Projects</a>
                                        </li>
                                        <li class="footer-li">
                                            <a href="../contact.html">Contact Us</a>
                                        </li>
                                    </ul>
                                </div>
                            </div>
                        </div>
                    </div>
                    <div class="col-xl-4 col-lg-6 col-md-6 col-sm-12">
                        <div class="last-main-data">
                            <div class="last-data-footer">
                                <p class="data-contact-footer">Contact Us</p>
                                <a href="tel:+919156171235" class="data-flex-footer pt-0">
                                        <img src="../assets/images/footer/call-data.svg" alt="call">
                                        <p>+91 9156171235 / 9096251235</p>
                                    </a>
                                <a href="mailto:sales@confierapowertech.com" class="data-flex-footer ">
                                        <img src="../assets/images/footer/mail-data.svg" alt="email">
                                        <p>sales@confierapowertech.com</p>
                                    </a>
                                <a href="https://surl.lt/oxhddu" target="_blank" class="data-flex-footer ">
                                        <img src="../assets/images/footer/location-data.svg" alt="location">
                                        <p>Sadgurukrupa bldg, Gurudatta Soc, Near Kalewadi Phata, Rahatni, Pune - 411017</p>
                                    </a>
                            </div>
                            <a href="../contact.html" class="data-appoint">
                                <p>Make Appointment</p>
                                <img src="../assets/images/footer/trac.png" alt="Make Appointment">
                            </a>
                        </div>
                    </div>
                </div>
                <div class="copy-right">
                    <p class="dato-copy">© 2026 <a href="../index.html">ConfiEra PowerTech Solutions Pvt Ltd</a>. All Rights Reserved. <span style="display:block; font-size:12px; opacity:0.85; margin-top:4px;">CIN: U35105PN2026PTC256131 | GST: 27AANCC8791J1ZU | PAN: AANCC8791J | TAN: PNEC22739D</span></p>
                    <div class="data-bottm-text">
                        <p>Designed &amp; Developed by <a href="https://www.hindustandigitalservices.com/" target="_blank"><img src="../assets/hds-logo.png" alt="Hindustan Digital Services"></a></p>
                    </div>
                </div>
            </div>
        </div>
        <!-- ========================= [ Footer Section Exit ] ========================= -->
    </div>
    <div class="bottom-line-scotter"></div>
    <a href="#" id="scroll"><i class="ri-arrow-up-s-line"></i></a>
    <!-- ========================= [ Floating Action Buttons ] ========================= -->
    <div class="floating-actions" id="floatingActions">
        <button type="button" class="floating-action floating-whatsapp" id="floatingWhatsappBtn" aria-label="Contact us on WhatsApp">
            <i class="ri-whatsapp-fill"></i>
            <span>WhatsApp</span>
        </button>
        <button type="button" class="floating-action floating-contact" id="floatingContactBtn" aria-label="Contact us">
            <i class="ri-phone-fill"></i>
            <span>Contact</span>
        </button>
    </div>
    <!-- ====================== [ Jquery File ] ========================= -->
    <script src="../assets/js/jquery.min.js"></script>
    <!-- ====================== [ Bootstrap Link File ] ========================= -->
    <script src="../assets/js/bootstrap.bundle.min.js"></script>
    <!-- ====================== [ gsap.js File ] ========================= -->
    <script src="../assets/js/gsap.min.js"></script>
    <!-- ====================== [ jquery-ui.min File ] ========================= -->
    <script src="../assets/js/jquery-ui.min.js"></script>
    <!-- ====================== [ jquery-migrate File ] ========================= -->
    <script src="../assets/js/jquery-migrate-1.2.1.min.js"></script>
    <!-- ====================== [ three.js File ] ========================= -->
    <script src="../assets/js/three.min.js"></script>
    <!-- ====================== [ hoverimage.js File ] ========================= -->
    <script src="../assets/js/hoverEffect_ca7gnr.js"></script>
    <!-- ====================== [ jquery.magnific.js File ] ========================= -->
    <script src="../assets/js/jquery.magnific-popup.js"></script>
    <!-- ====================== [ Observer File ] ========================= -->
    <script src="../assets/js/Observer.min.js"></script>
    <!-- ====================== [ Slick.js File ] ========================= -->
    <script src="../assets/js/slick.min.js"></script>
    <!-- ====================== [ Main File ] ========================= -->
    <script src="../assets/js/script.js"></script>
    <!-- ====================== [ Solar Calculator JS ] ========================= -->
    <script src="../assets/js/solar-calculator.js"></script>
    <!-- ====================== [ Location Page Initialization ] ========================= -->
    <script>
        jQuery(function($) {{
            $(".main-div-appoint").css("background-image", "url(../assets/imagess/DSC00008.JPG)");
            var citySelect = document.getElementById("solarCitySelect");
            if (citySelect) {{
                citySelect.value = "{loc['calc_city']}";
            }}
        }});
    </script>
</body>

</html>"""
    return html


def update_sitemap():
    sitemap_path = os.path.join(BASE_DIR, "sitemap.xml")
    content = open(sitemap_path, "r", encoding="utf-8").read()
    # Remove any existing /locations/ entries first to prevent duplicates
    content = re.sub(r"\s*<url>\s*<loc>https://confierapowertech\.com/locations/[^<]+</loc>.*?</url>", "", content, flags=re.DOTALL)

    location_entries = []
    for loc in LOCATIONS:
        location_entries.append(f"""  <url>
    <loc>https://confierapowertech.com/locations/{loc['slug']}.html</loc>
    <lastmod>2026-12-01</lastmod>
    <changefreq>weekly</changefreq>
    <priority>0.85</priority>
  </url>""")
    new_block = "\n".join(location_entries) + "\n</urlset>"
    content = content.replace("</urlset>", new_block)
    with open(sitemap_path, "w", encoding="utf-8") as f:
        f.write(content)
    print(f"Updated {sitemap_path} with {len(LOCATIONS)} location URLs.")


if __name__ == "__main__":
    for loc in LOCATIONS:
        out_path = os.path.join(LOCATIONS_DIR, f"{loc['slug']}.html")
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(render_page(loc))
        print(f"Created {out_path}")
    update_sitemap()
    print("Done generating all 9 location landing pages.")
