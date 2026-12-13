# -*- coding: utf-8 -*-
"""
Generates all 90 SEO-optimized Service x Location pages in /services/:
  10 SEO services (from CONFIERA POWERTECH SOLUTIONS PVT LTD SEO File (1).docx)
  x 9 SEO service locations (Pune, Mumbai, PCMC, Viman Nagar, Balewadi, Chinchwad, Aundh, Baner, Wakad).

Also:
  1. Adds a clean, idempotent "Specialized Solar Services in <Location>" directory
     to each /locations/<loc>.html page linking to all 10 /services/<svc>-<loc>.html pages.
  2. Updates /sitemap.xml with all 11 root URLs + 9 location URLs + 90 service-location URLs (110 unique URLs).
"""

import json
import os
import re
import xml.etree.ElementTree as ET

BASE_DIR = r"E:\Durgesh work\confiera-powertech"
SERVICES_DIR = os.path.join(BASE_DIR, "services")
LOCATIONS_DIR = os.path.join(BASE_DIR, "locations")
os.makedirs(SERVICES_DIR, exist_ok=True)

LASTMOD_DATE = "2026-12-08"

LOCATIONS = [
    {
        "slug": "pune",
        "name": "Pune",
        "region": "Pune, Maharashtra",
        "hq_note": "headquartered right in Rahatni, Pune (Near Kalewadi Phata, 411017)",
        "property_context": "independent bungalows, cooperative housing societies, IT parks, corporate offices, hospitals, educational campuses, warehouses, and manufacturing units across Pune",
        "engineering_note": "Pune enjoys strong solar irradiance across most of the year. Our Rahatni-based engineering team conducts thorough roof orientation checks, 3D shadow analysis, structural verification, and MSEDCL net metering coordination tailored to Pune residential, commercial, and industrial feeders.",
        "local_sectors": "bungalows in Kothrud and Sahakarnagar, housing societies across Pune, commercial offices, schools, and MIDC manufacturing facilities",
        "discom_note": "MSEDCL net metering liaisoning, electrical safety inspection, and bidirectional meter commissioning across Pune circles"
    },
    {
        "slug": "mumbai",
        "name": "Mumbai",
        "region": "Mumbai, Maharashtra",
        "hq_note": "serving Mumbai projects from our Rahatni, Pune EPC headquarters with dedicated field engineering and execution teams",
        "property_context": "cooperative housing societies, high-rise residential towers, corporate offices, hospitals, hotels, retail centers, and logistics warehouses across Mumbai",
        "engineering_note": "Mumbai rooftops require careful attention to coastal wind conditions, corrosion-resistant mounting structures, parapet and tank shading on compact urban terraces, waterproofing preservation, and Tata Power / Adani Electricity / BEST / MSEDCL grid integration.",
        "local_sectors": "high-rise housing societies, commercial office towers, healthcare clinics, hospitality properties, and port-corridor warehouses in Mumbai",
        "discom_note": "applicable Mumbai utility net metering approvals (Adani Electricity, Tata Power, BEST, or MSEDCL) and electrical safety compliance"
    },
    {
        "slug": "pcmc",
        "name": "PCMC",
        "region": "PCMC (Pimpri-Chinchwad), Pune",
        "hq_note": "operating directly from Rahatni inside Pimpri-Chinchwad (Near Kalewadi Phata, Pune - 411017)",
        "property_context": "automotive and engineering factories, industrial tin sheds, warehouses, commercial complexes, and rapidly growing residential townships across PCMC",
        "engineering_note": "Being based directly inside PCMC allows rapid site surveys across Bhosari, Pimpri, Chinchwad, Nigdi, Akurdi, and Rahatni — ensuring structurally audited GI shed mounting, safe HT/LT electrical integration, and responsive O&M support.",
        "local_sectors": "industrial sheds in Bhosari and Pimpri-Chinchwad, logistics warehouses, commercial showrooms, and PCMC cooperative housing societies",
        "discom_note": "MSEDCL net metering documentation, sanction load verification, and industrial electrical integration across PCMC divisions"
    },
    {
        "slug": "viman-nagar",
        "name": "Viman Nagar",
        "region": "Viman Nagar, Pune",
        "hq_note": "actively serving Viman Nagar from our Rahatni, Pune EPC headquarters",
        "property_context": "IT workspaces, corporate office buildings, hotels, hospitals, educational institutions, retail hubs, and modern housing societies across Viman Nagar",
        "engineering_note": "Viman Nagar commercial and residential rooftops frequently share terrace space with HVAC chillers, DG exhausts, lift rooms, and water tanks. Our site engineers map every obstruction to design high-yield, shadow-free Solar PV layouts with safe maintenance walkways.",
        "local_sectors": "corporate IT offices, hospitality venues, educational campuses, healthcare centers, and apartment societies in Viman Nagar",
        "discom_note": "MSEDCL net metering coordination, commercial load synchronization, and building electrical safety compliance in Viman Nagar"
    },
    {
        "slug": "balewadi",
        "name": "Balewadi",
        "region": "Balewadi, Pune",
        "hq_note": "located just minutes away in Rahatni, Pune for fast on-site engineering visits in Balewadi",
        "property_context": "high-rise residential towers, independent villas, Balewadi High Street commercial spaces, offices, clinics, and sports or educational facilities",
        "engineering_note": "Balewadi's high-rise clusters require accurate shadow modeling from neighboring towers and wind-rated mounting structures that protect terrace waterproofing while maximizing clean daytime power generation.",
        "local_sectors": "multi-tower housing societies, commercial high-street offices, clinics, retail showrooms, and independent residences in Balewadi",
        "discom_note": "MSEDCL net metering documentation and bidirectional meter commissioning for Balewadi domestic and commercial consumers"
    },
    {
        "slug": "chinchwad",
        "name": "Chinchwad",
        "region": "Chinchwad, Pune (PCMC)",
        "hq_note": "located immediately adjacent to Chinchwad in Rahatni, Pune - 411017",
        "property_context": "manufacturing plants, engineering workshops, metal tin-shed factories, industrial warehouses, commercial offices, and residential colonies across Chinchwad",
        "engineering_note": "Chinchwad industrial roofs demand careful truss and purlin load checks, corrosion-resistant GI mounting hardware, safe DC/AC cable trays, and planned shutdown scheduling so factory production continues smoothly during installation.",
        "local_sectors": "MIDC manufacturing units, sheet-metal and automotive workshops, warehouses, commercial buildings, and residential homes in Chinchwad",
        "discom_note": "MSEDCL industrial and residential net metering approvals, electrical inspectorate readiness, and commissioning support in Chinchwad"
    },
    {
        "slug": "aundh",
        "name": "Aundh",
        "region": "Aundh, Pune",
        "hq_note": "serving Aundh from our nearby Rahatni, Pune headquarters",
        "property_context": "independent bungalows, established cooperative housing societies, diagnostic clinics, retail outlets, schools, and offices across Aundh",
        "engineering_note": "Aundh features mature tree canopies and varied flat or sloped residential roofs. Our engineers perform multi-hour shadow evaluations, choose appropriate elevated or flush structures, and route cables cleanly to preserve property aesthetics.",
        "local_sectors": "private bungalows, heritage housing societies, medical clinics, coaching and educational centers, and commercial avenues in Aundh",
        "discom_note": "MSEDCL net metering liaisoning and PM Surya Ghar subsidy guidance for eligible Aundh residential consumers"
    },
    {
        "slug": "baner",
        "name": "Baner",
        "region": "Baner, Pune",
        "hq_note": "serving Baner from our nearby Rahatni, Pune office just across the Wakad-Baner corridor",
        "property_context": "corporate IT hubs, commercial complexes, hospitality venues, clinics, modern residential societies, and row houses across Baner",
        "engineering_note": "Baner's commercial towers and large housing societies run heavy daytime HVAC, elevator, and water-pumping loads. We size Solar PV arrays to match actual bill history, protect terrace waterproofing, and deliver clean string-inverter integration.",
        "local_sectors": "Baner corporate offices, IT workspaces, commercial plazas, residential societies, and luxury villas",
        "discom_note": "MSEDCL net metering coordination, commercial solar synchronization, and preventive O&M support across Baner"
    },
    {
        "slug": "wakad",
        "name": "Wakad",
        "region": "Wakad, Pune (PCMC)",
        "hq_note": "situated right next door to Wakad in Rahatni (Near Kalewadi Phata, Pune - 411017)",
        "property_context": "large cooperative housing societies, row houses, independent villas, schools, clinics, and commercial hubs across Wakad",
        "engineering_note": "Because our head office borders Wakad, our engineering and service teams respond quickly for society terrace surveys, elevated solar structure designs that keep terraces usable, and timely post-commissioning maintenance.",
        "local_sectors": "multi-wing Wakad housing societies, individual bungalows, schools, retail centers, and commercial offices",
        "discom_note": "MSEDCL net metering approvals and PM Surya Ghar documentation support for Wakad homes and housing societies"
    }
]


SERVICES = [
    {
        "slug": "solar-epc",
        "short_name": "Solar EPC",
        "icon": "ri-settings-5-line",
        "image": "assets/imagess/DSC00008.JPG",
        "badge_text": "Turnkey Engineering, Procurement & Construction",
        "h1_tpl": "Solar EPC Company in {loc}",
        "meta_title_tpl": "Solar EPC Company in {loc} | ConfiEra PowerTech Solutions",
        "meta_desc_tpl": "Turnkey solar EPC company in {loc}. We handle engineering design, equipment procurement, installation, testing and commissioning for rooftop and industrial projects.",
        "keywords_tpl": "solar EPC company in {loc}, solar EPC services {loc}, turnkey solar EPC {loc}, rooftop solar EPC contractor {loc}, solar EPC projects {region}",
        "img_alt_tpl": "Solar EPC engineering team installing rooftop solar panels in {loc}",
        "h2_tpl": "Turnkey Solar EPC Services in <span>{loc}</span>",
        "lead_tpl": "Looking for a dependable Solar EPC service in {loc} for residential, commercial, or industrial projects? ConfiEra PowerTech Solutions Pvt Ltd delivers complete Engineering, Procurement, and Construction under one roof.",
        "what_is_title": "What Is Turnkey Solar EPC?",
        "what_is_p1": "Solar EPC stands for Engineering, Procurement, and Construction — a unified project delivery model where every technical and execution stage is handled systematically by one accountable engineering team.",
        "what_is_p2_tpl": "Simply placing solar panels on a roof does not guarantee safe, long-term generation. In {loc}, our EPC workflow coordinates site assessment, structural verification, electrical integration, component selection, testing, and commissioning for {property_context}.",
        "properties": [
            "Residential buildings & cooperative housing societies",
            "Independent homes, villas & bungalows",
            "Commercial offices & retail properties",
            "Warehouses & logistics hubs",
            "Hospitals, hotels & educational institutions",
            "Industrial facilities & manufacturing units"
        ],
        "tech_sections": [
            {
                "title_tpl": "Engineering & Solar System Design in {loc}",
                "body_tpl": "Before any mounting begins in {loc}, our engineers evaluate roof dimensions, orientation, slope, shading obstacles, structural capacity, and existing electrical distribution. {engineering_note}"
            },
            {
                "title_tpl": "Equipment Procurement & Professional Installation",
                "body_tpl": "We procure PV modules, inverters, engineered mounting structures, DC/AC cabling, connectors, earthing, and surge protection matched to project specifications. During construction, arrays are securely anchored with clean cable routing and compliant grounding."
            }
        ],
        "features": [
            ("ri-compasses-2-line", "Site & Shadow Engineering", "Detailed evaluation of roof geometry, orientation, shading, and load profiles before sizing."),
            ("ri-shield-check-line", "Matched Component Procurement", "Tier-1 PV modules, inverters, GI structures, and certified AC/DC protection gear."),
            ("ri-plug-2-line", "Safe Electrical Integration", "Compliant earthing, surge protection, clean conduit routing, and grid synchronization."),
            ("ri-file-check-line", "Testing & Commissioning", "Full pre-commissioning checks plus ongoing operational guidance and O&M support.")
        ],
        "specs": [
            ("Project Delivery Scope", "End-to-End Engineering, Procurement, Construction, Testing & Commissioning"),
            ("Applicable Sectors", "Residential Societies, Commercial Complexes, Warehouses & Industrial Plants"),
            ("Engineering Studies", "Site Survey, Shading Assessment, Structural Review & Load Analysis"),
            ("Core Components", "Solar PV Modules, String/Hybrid Inverters, Mounting Structures, ACDB/DCDB & Cables"),
            ("Safety & Grounding", "Dedicated Earthing, Lightning Protection, DC/AC Isolators & Proper Cable Management"),
            ("Grid & Compliance", "Complete support for {discom_note}")
        ],
        "steps": [
            ("Site Assessment", "Evaluate roof area, structural condition, orientation, shading, and historical electricity bills."),
            ("System Engineering", "Determine optimal kWp capacity, module layout, inverter sizing, and electrical single-line design."),
            ("Equipment Procurement", "Source certified solar panels, inverters, mounting structures, cabling, and safety equipment."),
            ("Structural & Array Mounting", "Install corrosion-resistant mounting structures and secure PV modules cleanly."),
            ("Electrical Integration", "Complete DC/AC cabling, ACDB/DCDB protection panels, earthing, and inverter hookup."),
            ("Testing & Commissioning", "Inspect insulation, continuity, protection tripping, and commission the system for operation.")
        ],
        "faqs": [
            ("What does turnkey Solar EPC in {loc} include?",
             "Turnkey Solar EPC covers Engineering, Procurement, and Construction under one roof — including site survey, shadow and structural assessment, system design, equipment supply, mounting, electrical integration, testing, commissioning, and post-installation support across {loc}."),
            ("Which property types in {loc} can use ConfiEra's Solar EPC services?",
             "We deliver Solar EPC solutions for {local_sectors}, tailoring each design to the building's roof structure and actual electricity load."),
            ("Why is engineering design critical before installing solar in {loc}?",
             "{engineering_note}"),
            ("How does ConfiEra manage projects in {loc}?",
             "ConfiEra PowerTech Solutions Pvt Ltd is {hq_note}, allowing our engineering and commissioning specialists to coordinate site surveys, execution supervision, and technical support reliably.")
        ]
    },
    {
        "slug": "solar-installation",
        "short_name": "Solar Installation",
        "icon": "ri-tools-line",
        "image": "assets/imagess/DSC00002.JPG",
        "badge_text": "Certified Rooftop & Property Solar Installers",
        "h1_tpl": "Solar Panel Installation in {loc}",
        "meta_title_tpl": "Solar Panel Installation in {loc} | ConfiEra PowerTech Solutions",
        "meta_desc_tpl": "Professional solar panel installation in {loc} for homes, offices and factories. Site survey, custom design, installation and net metering support.",
        "keywords_tpl": "solar panel installation in {loc}, solar installation {loc}, solar panel installers {loc}, rooftop solar installation {loc}, solar system installation {region}",
        "img_alt_tpl": "Technician mounting solar panels on a rooftop in {loc}",
        "h2_tpl": "Professional Solar Panel Installation in <span>{loc}</span>",
        "lead_tpl": "ConfiEra PowerTech Solutions Pvt Ltd provides professional solar panel installation in {loc} for residential, commercial, and industrial properties — managing every step from initial site survey to testing and commissioning.",
        "what_is_title": "Experienced Solar Panel Installers in {loc}",
        "what_is_p1": "Choosing experienced solar panel installers is essential for achieving dependable solar generation and long-term electrical safety. Every property has distinct electricity consumption patterns, roof space, structural traits, and future energy goals.",
        "what_is_p2_tpl": "For {property_context}, we evaluate the installation site and recommend a practical Solar PV configuration focused on proper panel orientation, secure structural mounting, clean cable management, and seamless inverter integration.",
        "properties": [
            "Independent residential homes & villas",
            "Cooperative housing societies",
            "Commercial buildings, offices & shops",
            "Schools, colleges & institutions",
            "Manufacturing units & workshops",
            "Warehouses & industrial sheds"
        ],
        "tech_sections": [
            {
                "title_tpl": "Complete Solar System Installation in {loc}",
                "body_tpl": "A properly planned solar system installation involves far more than placing panels on a terrace. {engineering_note} Based on this site evaluation, we finalize capacity, mounting arrangement, inverter location, and protection devices."
            },
            {
                "title_tpl": "Rooftop Solar Installation Standards",
                "body_tpl": "Rooftops in {loc} offer valuable unused space to generate clean electricity without requiring extra land. Our installation teams ensure wind-safe anchoring, sealed cable entries, proper earthing, and thorough post-installation functional checks."
            }
        ],
        "features": [
            ("ri-sun-line", "Optimal Panel Positioning", "Panels aligned for maximum sunlight capture and minimal daytime shading."),
            ("ri-hammer-line", "Secure Structural Mounting", "Roof-appropriate mounting frames engineered for wind load and waterproofing safety."),
            ("ri-flashlight-line", "Clean Cable Management", "Neat DC/AC conduit routing, MC4 terminations, and dedicated safety isolators."),
            ("ri-customer-service-2-line", "End-to-End Handover", "Complete testing, monitoring walkthrough, and responsive post-installation support.")
        ],
        "specs": [
            ("Installation Types", "RCC Flat Terrace, Sloped Roof, Elevated Pergola & Industrial Metal Shed"),
            ("Property Categories", "Residential Homes, Housing Societies, Offices, Shops, Warehouses & Factories"),
            ("Site Assessment", "Roof Area, Structural Condition, Shading Check & Electricity Bill Review"),
            ("Electrical Scope", "Inverter Mounting, AC/DC Protection Boxes, Earthing & Safe Tie-In"),
            ("Grid Integration", "Support for {discom_note}"),
            ("Service Coverage", "Dedicated site visits & supervision across {region}")
        ],
        "steps": [
            ("Electricity & Site Review", "Inspect the roof condition, available space, shading, and recent utility bills."),
            ("Capacity & Layout Planning", "Select practical kWp capacity and arrange panels for unobstructed sunlight."),
            ("Structure Assembly", "Anchor galvanized mounting frames securely without compromising roof waterproofing."),
            ("Solar Panel & Inverter Setup", "Mount PV modules and install the solar inverter in a well-ventilated, accessible zone."),
            ("Safety & Electrical Wiring", "Route UV-protected DC cables, install ACDB/DCDB protection, and complete earthing."),
            ("Testing & Net Metering", "Verify electrical output, safety cutoffs, and support {loc} net metering activation.")
        ],
        "faqs": [
            ("What properties can get solar panel installation in {loc}?",
             "We install rooftop solar systems for {local_sectors}, designing each configuration around actual electricity consumption and roof space."),
            ("How do you protect roofs during solar panel installation in {loc}?",
             "We inspect roof type and age during the survey, use corrosion-resistant structures with appropriate anchoring or ballasted designs, and seal cable routing cleanly."),
            ("Do you help with net metering after installing solar panels in {loc}?",
             "Yes. Our team guides and supports {discom_note} so surplus daytime solar generation is properly credited."),
            ("How can I book a site survey for solar installation in {loc}?",
             "ConfiEra PowerTech is {hq_note}. Call +91 9156171235 or submit an appointment request to schedule an engineering visit in {loc}.")
        ]
    },
    {
        "slug": "solar-pv-systems",
        "short_name": "Solar PV Systems",
        "icon": "ri-grid-line",
        "image": "assets/images/services/image-1.png",
        "badge_text": "Grid-Tied, Off-Grid & Hybrid Photovoltaic Systems",
        "h1_tpl": "Solar PV Systems in {loc}",
        "meta_title_tpl": "Solar PV Systems in {loc} | ConfiEra PowerTech Solutions",
        "meta_desc_tpl": "Grid-tied, hybrid and off-grid solar PV systems in {loc}, engineered to reduce electricity bills. Complete supply, installation and maintenance.",
        "keywords_tpl": "solar PV system {loc}, solar PV plant {loc}, grid-tied solar PV {loc}, photovoltaic system installation {loc}, solar PV solutions {region}",
        "img_alt_tpl": "Solar PV panel array installed in {loc} by ConfiEra PowerTech Solutions",
        "h2_tpl": "Custom Solar PV Systems in <span>{loc}</span>",
        "lead_tpl": "ConfiEra PowerTech Solutions Pvt Ltd engineers and installs Solar PV systems in {loc} — converting abundant sunlight into clean alternating-current power tailored to your property's consumption and rooftop conditions.",
        "what_is_title": "What Is a Solar PV System?",
        "what_is_p1": "Solar PV (Photovoltaic) technology uses semiconductor solar cells inside PV modules to convert sunlight directly into DC electricity, which a solar inverter converts into usable AC electricity synchronized with your building's electrical distribution.",
        "what_is_p2_tpl": "Choosing the right Solar PV configuration in {loc} depends on electricity consumption patterns, roof orientation, shadow conditions, and backup needs across {property_context}.",
        "properties": [
            "Grid-tied residential rooftop PV systems",
            "Housing society common-meter Solar PV plants",
            "Commercial office & retail Solar PV setups",
            "Educational & healthcare Solar PV campuses",
            "Industrial factory & warehouse Solar PV plants",
            "Hybrid battery-backed Solar PV installations"
        ],
        "tech_sections": [
            {
                "title_tpl": "Site-Specific Solar PV Planning in {loc}",
                "body_tpl": "An effective Solar PV plant starts with detailed venue analysis rather than a generic kit. {engineering_note} This ensures panel strings, inverter MPPT channels, and AC/DC cabling match real site conditions."
            },
            {
                "title_tpl": "Scalable Solar PV for Homes, Businesses & Industry",
                "body_tpl": "From compact residential rooftops to high-load commercial buildings and expansive industrial sheds in {loc}, Solar PV systems utilize existing roof space cleanly and operate reliably for decades with scheduled inspection."
            }
        ],
        "features": [
            ("ri-sun-foggy-line", "Clean Renewable Power", "Converts sunlight directly into usable electricity with zero fuel or moving parts."),
            ("ri-building-2-line", "Uses Existing Rooftops", "Generates power on unused residential, commercial, or industrial roofs without extra land."),
            ("ri-equalizer-line", "Load-Matched Sizing", "PV capacity calibrated to real kWh usage, tariff structure, and shadow-free roof area."),
            ("ri-pulse-line", "Real-Time Monitoring", "Track daily solar generation and inverter performance via smart monitoring platforms.")
        ],
        "specs": [
            ("PV System Types", "Grid-Tied (On-Grid), Hybrid (Solar + Battery + Grid) & Off-Grid PV"),
            ("Core Equipment", "Solar PV Modules, Solar Inverter, Mounting Structures & Monitoring Unit"),
            ("Cabling & Protection", "UV-Rated DC Cables, AC Cables, Surge Protection & Proper Earthing"),
            ("Pre-Design Checks", "Energy Usage, Roof Area, Orientation, Shading & Structural Strength"),
            ("Compliance & Grid", "Support for {discom_note}"),
            ("Long-Term Care", "Preventive Solar O&M / AMC inspection and generation diagnostics")
        ],
        "steps": [
            ("Venue & Load Analysis", "Review past electricity bills, sanctioned load, roof size, slope, and shading."),
            ("PV Configuration Selection", "Choose on-grid or hybrid PV architecture and size the kWp array accurately."),
            ("Engineering Layout", "Design string configuration, inverter location, conduit path, and safety devices."),
            ("Equipment Supply", "Provide high-efficiency PV modules, certified inverters, and engineered frames."),
            ("Installation & Wiring", "Mount PV arrays, connect DC/AC circuits, and install dedicated earthing."),
            ("Testing & Commissioning", "Verify inverter synchronization, protection safety, and handover monitoring.")
        ],
        "faqs": [
            ("What components make up a Solar PV system in {loc}?",
             "A complete Solar PV system includes solar PV modules, a grid-tied or hybrid inverter, engineered mounting structures, DC and AC cables, connectors, electrical protection gear, earthing, and monitoring equipment."),
            ("Should I choose an on-grid or hybrid Solar PV system in {loc}?",
             "Grid-tied Solar PV is ideal for maximizing bill reduction via net metering where grid supply is steady, while hybrid Solar PV adds battery storage for backup power during outages."),
            ("What factors do you inspect before designing a Solar PV plant in {loc}?",
             "We check current energy consumption, shadow-free rooftop space, structural strength, roof direction, existing electrical panels, and applicable {loc} utility guidelines."),
            ("Does ConfiEra support both small and large Solar PV projects in {loc}?",
             "Yes. With 10+ years experience, 700+ installations, and 17 MW executed capacity, we engineer Solar PV systems for {local_sectors}.")
        ]
    },
    {
        "slug": "residential-solar-installation",
        "short_name": "Residential Solar",
        "icon": "ri-home-4-line",
        "image": "assets/imagess/dji_fly_20261001_134246_0145_1790865720172_photo.JPG",
        "badge_text": "Homes, Bungalows & Housing Societies",
        "h1_tpl": "Residential Solar Installation in {loc}",
        "meta_title_tpl": "Residential Solar Installation in {loc} | ConfiEra PowerTech",
        "meta_desc_tpl": "Rooftop solar for homes, bungalows and housing societies in {loc}. Lower monthly electricity bills with expert installation, subsidy guidance and net metering.",
        "keywords_tpl": "residential solar installation {loc}, home solar panels {loc}, rooftop solar for homes {loc}, housing society solar {loc}, solar for bungalow {loc}",
        "img_alt_tpl": "House with rooftop solar panels installed in {loc}",
        "h2_tpl": "Residential & Housing Society Solar in <span>{loc}</span>",
        "lead_tpl": "ConfiEra PowerTech Solutions Pvt Ltd provides tailored residential solar installation in {loc} for independent houses, bungalows, villas, and cooperative housing societies looking to lower electricity bills cleanly and safely.",
        "what_is_title": "Why Choose Residential Rooftop Solar in {loc}?",
        "what_is_p1": "Modern homes rely on electricity continuously for air conditioning, water pumping, lighting, refrigeration, home offices, and appliances. A professionally engineered rooftop solar system lets homeowners generate clean power directly from unused roof space.",
        "what_is_p2_tpl": "Rather than forcing an oversized kit onto every terrace, our engineers study your {loc} home's actual electricity usage, roof orientation, shading, and structural condition to size an efficient, long-lasting residential solar plant.",
        "properties": [
            "Independent bungalows & row houses",
            "Luxury villas & sloped-roof homes",
            "Cooperative housing society common meters",
            "Society lifts, water pumps & corridor lighting",
            "Residential terrace pergola / elevated solar setups",
            "Grid-tied & battery-backup home solar systems"
        ],
        "tech_sections": [
            {
                "title_tpl": "Residential Roof Evaluation & Safety in {loc}",
                "body_tpl": "{engineering_note} We also plan clean concealed or conduit cable routing, accessible inverter placement, and proper earthing and surge protection for complete household electrical safety."
            },
            {
                "title_tpl": "Housing Societies & PM Surya Ghar Guidance",
                "body_tpl": "Eligible residential rooftop consumers in {loc} may qualify for central financial assistance under applicable PM Surya Ghar scheme norms. Our team guides homeowners and societies on current eligibility, approved equipment, and net metering documentation."
            }
        ],
        "features": [
            ("ri-home-smile-line", "Tailored Home Sizing", "Capacity matched to your household kWh consumption — never oversized or undersized."),
            ("ri-building-line", "Housing Society Ready", "Ideal for offsetting lift, water pump, parking, and common-area society bills."),
            ("ri-shield-star-line", "Household Safety First", "Properly anchored mounts, neat protected cabling, ACDB/DCDB, and earthing."),
            ("ri-government-line", "Subsidy & Net Metering Help", "Clear guidance on PM Surya Ghar eligibility and utility net metering steps.")
        ],
        "specs": [
            ("Residential Applications", "Independent Homes, Bungalows, Villas & Cooperative Housing Societies"),
            ("Typical Capacity Range", "1 kW to 10 kW+ (Individual Homes) | 10 kW to 200 kW+ (Housing Societies)"),
            ("Roof Assessment Checks", "Available Space, Orientation, Tree/Tower Shading & Structural Strength"),
            ("System Components", "Solar PV Modules, Smart Inverter, Mounting Frame, AC/DC Protection & Earthing"),
            ("Subsidy Guidance", "Guidance on current PM Surya Ghar central scheme norms where eligible"),
            ("Utility Coordination", "Support for {discom_note}")
        ],
        "steps": [
            ("Site Evaluation", "Assess your {loc} home or society roof and review past monthly electricity bills."),
            ("Solar Panel Design", "Determine system capacity, mounting height, and shadow-free panel placement."),
            ("Equipment Selection", "Select approved PV modules, inverter, mounting hardware, and safety gear."),
            ("Solar Panel Installation", "Mount structures and panels neatly with waterproofing care."),
            ("Electrical Connections", "Install inverter, protection boxes, earthing, and safe home/grid tie-in."),
            ("Evaluation & Commissioning", "Test generation and safety, and support net metering & subsidy steps.")
        ],
        "faqs": [
            ("Can housing societies in {loc} install rooftop solar for common area bills?",
             "Yes. Housing societies across {loc} use rooftop solar to offset electricity consumed by elevators, water pumps, corridor lighting, and common facilities, subject to terrace availability and society approvals."),
            ("Are homeowners in {loc} eligible for PM Surya Ghar solar subsidy?",
             "Eligible residential rooftop consumers may qualify for central financial assistance under PM Surya Ghar norms depending on customer category, capacity, and current official guidelines. We explain exact requirements during the site visit."),
            ("Does a larger roof always mean installing a bigger residential solar system?",
             "No. Capacity should match your actual electricity consumption, connected load, and tariff structure rather than blindly filling the entire roof."),
            ("How does ConfiEra handle shading or waterproofing on {loc} residential roofs?",
             "Our engineers inspect shading patterns and roof surface condition first, designing elevated or properly anchored mounts and sealed cable entries to protect roof integrity.")
        ]
    },
    {
        "slug": "industrial-solar-installation",
        "short_name": "Industrial Solar Installation",
        "icon": "ri-factory-line",
        "image": "assets/IMG_20241028_150445.jpg",
        "badge_text": "Factories, Manufacturing Units & Warehouses",
        "h1_tpl": "Industrial Solar Installation in {loc}",
        "meta_title_tpl": "Industrial Solar Installation in {loc} | ConfiEra PowerTech",
        "meta_desc_tpl": "Industrial solar installation in {loc} for factories, warehouses and manufacturing units. Reduce operating power costs with engineered solar systems.",
        "keywords_tpl": "industrial solar installation {loc}, solar for factories {loc}, industrial solar company {loc}, warehouse solar {loc}, industrial solar EPC {region}",
        "img_alt_tpl": "Industrial solar panels installed on a factory building in {loc}",
        "h2_tpl": "Industrial Solar Installation for Factories in <span>{loc}</span>",
        "lead_tpl": "ConfiEra PowerTech Solutions Pvt Ltd delivers engineered industrial solar installation in {loc} for factories, manufacturing plants, workshops, and warehouses — helping industries utilize expansive roofs safely while managing operational energy expenses.",
        "what_is_title": "Why Industries in {loc} Adopt Solar Power",
        "what_is_p1": "Industrial facilities require heavy continuous electricity for production machinery, motors, compressors, HVAC, cooling, lighting, and automation. Compared to residential setups, industrial solar projects involve higher capacities, larger roof spans, and complex existing electrical infrastructure.",
        "what_is_p2_tpl": "Our industrial EPC engineers evaluate your {loc} facility's load profile, roof structure, and switchgear setup so your Solar PV plant integrates cleanly with minimal disruption to factory operations.",
        "properties": [
            "Manufacturing plants & assembly units",
            "Engineering & automotive workshops",
            "Logistics warehouses & cold storages",
            "Processing & packaging facilities",
            "Industrial tin-shed & RCC factory buildings",
            "Large commercial-industrial campuses"
        ],
        "tech_sections": [
            {
                "title_tpl": "Technical Roof & Energy Assessment in {loc}",
                "body_tpl": "Before installing solar on an industrial building in {loc}, we assess roof orientation, shading, purlin/truss structural limits, sheet condition, cable tray routes, inverter placement, servicing walkways, and existing HT/LT electrical panels."
            },
            {
                "title_tpl": "Coordinated EPC With Minimal Downtime",
                "body_tpl": "Structured EPC planning ensures rooftop mounting and DC cabling proceed smoothly while electrical tie-in and synchronization are scheduled cleanly around factory shifts. {engineering_note}"
            }
        ],
        "features": [
            ("ri-building-3-line", "Load & Tariff Analysis", "System capacity engineered from true energy consumption rather than guesswork."),
            ("ri-shield-check-line", "Structural Safety Checks", "Roof material, age, truss capacity, and wind loads verified before mounting."),
            ("ri-timer-flash-line", "Minimal Factory Disruption", "Planned execution and scheduled grid tie-in keep production lines running."),
            ("ri-plug-line", "Switchgear Integration", "Clean synchronization with industrial electrical panels, protection & earthing.")
        ],
        "specs": [
            ("Industrial Facilities", "Factories, Manufacturing Units, Workshops, Cold Storages & Warehouses"),
            ("Roof Structures", "Tin/Metal Shed GI Mounting, Standing-Seam Non-Penetrative & RCC Frames"),
            ("Engineering Scope", "Site Survey, Load Study, CAD Array Layout, Cable Routing & Electrical Design"),
            ("Safety Systems", "String Combiner/DCDB, AC Protection, Dual Earthing & Lightning Arrestors"),
            ("Grid & Regulatory", "Support for {discom_note}"),
            ("Operations & Maintenance", "Preventive industrial Solar O&M / AMC and performance tracking")
        ],
        "steps": [
            ("Site Survey", "Inspect the industrial roof structure, sheet condition, and electrical room."),
            ("Energy Assessment", "Analyze electricity bills, connected load, and operating shift profiles."),
            ("Engineering Design", "Plan PV layout, mounting hardware, inverter locations, and cable routes."),
            ("Equipment Procurement", "Supply industrial-grade PV modules, string inverters, frames, and protection."),
            ("Installation", "Execute structural mounting, DC/AC cabling, and switchgear integration safely."),
            ("Testing & Commissioning", "Perform full electrical testing and commission the plant for operation.")
        ],
        "faqs": [
            ("How does ConfiEra ensure industrial solar installation won't disrupt factory work in {loc}?",
             "Through structured EPC scheduling, rooftop mounting and DC wiring happen overhead while electrical tie-in is planned during coordinated low-load or scheduled shutdown windows."),
            ("What do you check on a factory roof before installing solar in {loc}?",
             "We inspect roof dimensions, structural limits, sheet material and age, wind exposure, shading, maintenance access, cable paths, inverter mounting space, and existing electrical panels."),
            ("Should industrial solar fill 100% of a factory's roof area?",
             "Not necessarily. Optimal kWp capacity is determined by technical analysis of actual electricity consumption, sanctioned load, roof condition, and required maintenance walkways."),
            ("Do you provide industrial solar support across {loc} and nearby MIDC belts?",
             "Yes. ConfiEra PowerTech is {hq_note}, and we actively serve {local_sectors}.")
        ]
    },
    {
        "slug": "commercial-solar-power-plant",
        "short_name": "Commercial Solar Plant",
        "icon": "ri-building-line",
        "image": "assets/images/services/image-2.png",
        "badge_text": "Offices, Hospitals, Hotels, Malls & Schools",
        "h1_tpl": "Commercial Solar Power Plant in {loc}",
        "meta_title_tpl": "Commercial Solar Power Plant in {loc} | ConfiEra PowerTech",
        "meta_desc_tpl": "Set up a commercial solar power plant in {loc} for offices, malls, hospitals, hotels and schools. Cut daytime electricity costs with dependable EPC installation.",
        "keywords_tpl": "commercial solar power plant {loc}, commercial solar installation {loc}, solar for offices {loc}, commercial rooftop solar {loc}, solar for hospitals and schools {loc}",
        "img_alt_tpl": "Commercial building with rooftop solar power plant in {loc}",
        "h2_tpl": "Commercial Solar Power Plant Solutions in <span>{loc}</span>",
        "lead_tpl": "ConfiEra PowerTech Solutions Pvt Ltd engineers and commissions commercial solar power plants in {loc} for offices, IT spaces, hospitals, hotels, malls, warehouses, and educational institutions seeking reliable daytime clean energy.",
        "what_is_title": "What Is a Commercial Solar Power Plant?",
        "what_is_p1": "A commercial solar power plant is a photovoltaic electricity generation system engineered to supply renewable power to a business or institutional property. Typical components include Solar PV modules, commercial inverters, mounting structures, cabling, protection equipment, and monitoring.",
        "what_is_p2_tpl": "Commercial buildings in {loc} run heavy daytime loads for HVAC, lighting, elevators, IT equipment, and refrigeration — aligning directly with peak solar generation hours.",
        "properties": [
            "Corporate offices & IT workspaces",
            "Shopping complexes & retail showrooms",
            "Hospitals, clinics & diagnostic centers",
            "Hotels, resorts & hospitality venues",
            "Schools, colleges & educational campuses",
            "Commercial warehouses & business parks"
        ],
        "tech_sections": [
            {
                "title_tpl": "Commercial Roof & Load Planning in {loc}",
                "body_tpl": "Every commercial building has unique roof equipment, electrical connections, and occupancy schedules. {engineering_note} We evaluate space availability, structural strength, orientation, shading, and maintenance access before finalizing the plant capacity."
            },
            {
                "title_tpl": "Business Solar EPC Under One Accountable Team",
                "body_tpl": "Commercial solar is a long-term capital asset that deserves rigorous planning. Our EPC workflow coordinates engineering, Tier-1 procurement, neat rooftop execution, electrical tie-in, testing, commissioning, and ongoing AMC support."
            }
        ],
        "features": [
            ("ri-sun-line", "Daytime Peak Matching", "Generates peak solar power during business hours when HVAC and office loads peak."),
            ("ri-building-4-line", "Multi-Sector Expertise", "Tailored designs for offices, hospitals, hotels, retail spaces, and campuses."),
            ("ri-shield-keyhole-line", "Safe Infrastructure Tie-In", "Seamless integration with commercial electrical distribution and protection gear."),
            ("ri-line-chart-line", "Long-Term Cost Control", "Helps businesses stabilize daytime energy expenses and advance sustainability goals.")
        ],
        "specs": [
            ("Commercial Sectors", "Offices, IT Parks, Retail Malls, Hotels, Hospitals, Schools & Warehouses"),
            ("System Architecture", "Grid-Tied Commercial Solar PV & Hybrid Commercial Backup Plants"),
            ("Pre-Project Audits", "Daytime Load Profile, Roof Condition, Shading Map & Switchgear Inspection"),
            ("Core Deliverables", "PV Array, Commercial Inverters, Mounting Frames, AC/DC Protection & Monitoring"),
            ("Utility & Approvals", "Support for {discom_note}"),
            ("Lifecycle Support", "Commissioning acceptance testing plus preventive Solar O&M / AMC")
        ],
        "steps": [
            ("Site Evaluation", "Assess the commercial building, rooftop obstructions, electricity usage, and tariff."),
            ("Solar System Design", "Size the Solar PV plant and engineer panel rows, walkways, and inverter placement."),
            ("Equipment Selection", "Specify commercial PV modules, inverters, frames, cables, and safety switchgear."),
            ("Installation", "Assemble mounting structures, panels, inverters, and protected cabling cleanly."),
            ("Testing", "Inspect electrical insulation, protection systems, earthing, and inverter sync."),
            ("Commissioning", "Commission the plant with full handover documentation and generation monitoring.")
        ],
        "faqs": [
            ("Which commercial buildings in {loc} benefit most from rooftop solar?",
             "Offices, IT workspaces, clinics, hospitals, hotels, retail showrooms, warehouses, and schools in {loc} benefit strongly because their peak electricity usage occurs during sunny daytime hours."),
            ("How do you determine commercial solar plant capacity in {loc}?",
             "We analyze your actual daytime electricity consumption, sanction load, usable shadow-free terrace area, and structural roof capacity before recommending the optimal kWp plant size."),
            ("Can commercial roofs with AC chillers or water tanks still host solar panels?",
             "Yes. During our {loc} site survey, we map existing terrace equipment and design a layout that avoids shading while keeping clear access for servicing both HVAC units and solar arrays."),
            ("Does ConfiEra handle full commercial Solar EPC and maintenance in {loc}?",
             "Yes — from engineering design and component supply to installation, net metering support, commissioning, and scheduled O&M / AMC.")
        ]
    },
    {
        "slug": "hybrid-solar-system",
        "short_name": "Hybrid Solar System",
        "icon": "ri-battery-2-charge-line",
        "image": "assets/images/about/image-3.png",
        "badge_text": "Solar Power + Battery Storage + Grid",
        "h1_tpl": "Hybrid Solar System in {loc}",
        "meta_title_tpl": "Hybrid Solar System in {loc} | ConfiEra PowerTech Solutions",
        "meta_desc_tpl": "Hybrid solar systems in {loc} combining solar panels, battery backup and grid connectivity for uninterrupted power. Engineered for homes, clinics and offices.",
        "keywords_tpl": "hybrid solar system {loc}, solar with battery backup {loc}, hybrid solar inverter {loc}, solar battery system {loc}, hybrid solar for home and business {region}",
        "img_alt_tpl": "Hybrid solar system with battery backup and inverter in {loc}",
        "h2_tpl": "Hybrid Solar System With Battery Backup in <span>{loc}</span>",
        "lead_tpl": "Looking for a dependable Hybrid Solar System in {loc} for your home, clinic, office, or commercial facility? ConfiEra PowerTech Solutions Pvt Ltd integrates Solar PV generation with battery storage and grid power for continuous energy reliability.",
        "what_is_title": "What Is a Hybrid Solar System?",
        "what_is_p1": "A hybrid solar system connects Solar PV panels to a specialized hybrid inverter, battery storage bank, and the utility grid. Clean solar electricity powers daytime loads directly, charges batteries with surplus generation, and coordinates seamlessly with grid supply.",
        "what_is_p2_tpl": "When grid outages occur, stored battery power automatically supports designated essential loads — making hybrid systems ideal for {loc} homes, work-from-home setups, clinics, and offices requiring uninterrupted power.",
        "properties": [
            "Homes & villas needing outage backup",
            "Work-from-home & smart home setups",
            "Medical clinics, labs & pharmacies",
            "Small offices, IT desks & retail shops",
            "Commercial buildings with critical loads",
            "Industrial offices & essential control panels"
        ],
        "tech_sections": [
            {
                "title_tpl": "Right-Sizing Solar & Battery Capacity in {loc}",
                "body_tpl": "Effective hybrid solar engineering balances PV array size with realistic battery capacity and backup duration. We evaluate daily kWh consumption, peak load, critical backup appliances, roof area, and backup hours needed before recommending a system in {loc}."
            },
            {
                "title_tpl": "Safe Hybrid Integration & Commissioning",
                "body_tpl": "{engineering_note} Our installation includes dedicated DC/AC protection, proper battery ventilation/placement, clean critical-load distribution wiring, earthing, and full operational testing."
            }
        ],
        "features": [
            ("ri-battery-charge-line", "Uninterrupted Backup Power", "Keeps lights, fans, Wi-Fi, computers, refrigerators, and critical equipment running."),
            ("ri-sun-line", "Smart Energy Prioritization", "Uses solar first, stores surplus in batteries, and draws grid power only as needed."),
            ("ri-settings-4-line", "Matched Battery Sizing", "Battery bank engineered to your essential load watts and desired backup hours."),
            ("ri-shield-check-line", "Protected Installation", "Safe hybrid inverter wiring, battery protection, earthing, and neat load segregation.")
        ],
        "specs": [
            ("System Architecture", "Solar PV Array + Hybrid Inverter + Battery Bank + Grid Connectivity"),
            ("Typical Backup Loads", "Lighting, Fans, Wi-Fi/Networking, Workstations, Clinics & Refrigeration"),
            ("Design Inputs", "Daily Usage, Critical Load List, Required Backup Duration & Roof Area"),
            ("Core Components", "PV Modules, Hybrid Solar Inverter, Storage Batteries, ACDB/DCDB & Cables"),
            ("Safety & Installation", "Dedicated Earthing, Battery Protection, Load Segregation & Safe Routing"),
            ("Grid Support", "Guidance on {discom_note} where applicable")
        ],
        "steps": [
            ("Load & Backup Audit", "Identify total daily consumption and isolate critical appliances needing backup."),
            ("Roof & Site Survey", "Inspect your {loc} roof area, orientation, shading, and inverter/battery room."),
            ("Hybrid System Design", "Match Solar PV kWp, hybrid inverter rating, and battery bank kWh capacity."),
            ("Equipment Procurement", "Supply certified PV modules, hybrid inverter, storage batteries, and protection."),
            ("Installation & Segregation", "Mount panels, install inverter and batteries, and wire critical backup circuits."),
            ("Testing & Handover", "Test automatic grid-to-battery changeover, charging behavior, and monitoring.")
        ],
        "faqs": [
            ("How does a hybrid solar system differ from a standard on-grid system in {loc}?",
             "Standard on-grid systems shut down during grid outages for safety. A hybrid solar system includes battery storage and a hybrid inverter so critical loads continue running seamlessly when the grid goes down."),
            ("What appliances can a residential or clinic hybrid solar system run?",
             "Depending on inverter and battery sizing, hybrid systems commonly support lighting, fans, Wi-Fi routers, laptops, medical/diagnostic equipment, security systems, and refrigerators."),
            ("How do you decide battery capacity for a hybrid system in {loc}?",
             "We calculate the exact wattage of your essential backup loads and your target backup duration (in hours), then match it with expected daytime solar generation."),
            ("Can ConfiEra design hybrid solar systems for commercial offices in {loc} too?",
             "Yes. We design hybrid solar solutions for {local_sectors} where continuous daytime power and backup resilience are priorities.")
        ]
    },
    {
        "slug": "subsidy-solar-installation",
        "short_name": "Subsidy Solar Installation",
        "icon": "ri-government-line",
        "image": "assets/imagess/DSC00014.JPG",
        "badge_text": "PM Surya Ghar Subsidy Guidance & Net Metering",
        "h1_tpl": "Subsidy Solar System Installation in {loc}",
        "meta_title_tpl": "Subsidy Solar Installation in {loc} | ConfiEra PowerTech",
        "meta_desc_tpl": "Install rooftop solar in {loc} under applicable government subsidy schemes like PM Surya Ghar. Complete guidance on eligibility, approved equipment and net metering.",
        "keywords_tpl": "solar subsidy installation {loc}, PM Surya Ghar {loc}, rooftop solar subsidy {loc}, government solar subsidy {loc}, subsidised solar panels {region}",
        "img_alt_tpl": "Home rooftop solar system installed under PM Surya Ghar subsidy in {loc}",
        "h2_tpl": "Subsidy Solar System Installation in <span>{loc}</span>",
        "lead_tpl": "Planning a subsidy-supported rooftop solar system in {loc}? ConfiEra PowerTech Solutions Pvt Ltd guides eligible homeowners and housing societies through current scheme norms, approved technical standards, installation, and net metering.",
        "what_is_title": "Understanding Solar Subsidy Eligibility",
        "what_is_p1": "A subsidy solar system refers to a rooftop Solar PV installation where an eligible residential consumer receives financial assistance under an applicable government program (such as PM Surya Ghar Muft Bijli Yojana, offering central subsidy norms up to ₹78,000 depending on capacity and scheme rules).",
        "what_is_p2_tpl": "Subsidy eligibility, permitted capacities, approved components, and portal workflows are governed by official scheme guidelines and can be updated over time. We help {loc} property owners confirm current rules before finalizing system sizing.",
        "properties": [
            "Eligible independent residential homes",
            "Bungalows & row houses with domestic meters",
            "Eligible cooperative housing society common systems",
            "DCR / ALMM compliant rooftop Solar PV setups",
            "Grid-tied residential installations with net metering",
            "Upgraded domestic solar configurations"
        ],
        "tech_sections": [
            {
                "title_tpl": "Scheme Requirements & Approved Components in {loc}",
                "body_tpl": "Government-assisted rooftop projects require specific component compliance, safe mounting standards, proper earthing, and utility inspection. We clarify customer category eligibility, permitted kW slabs, documentation, and technical criteria upfront."
            },
            {
                "title_tpl": "Quality Engineering Beyond the Subsidy",
                "body_tpl": "{engineering_note} Even when installing a subsidy-eligible system, structural safety, clean DC/AC wiring, and accurate load matching remain essential for 25-year performance."
            }
        ],
        "features": [
            ("ri-file-list-3-line", "Clear Eligibility Check", "Verify current official scheme rules, customer category, and capacity limits upfront."),
            ("ri-checkbox-circle-line", "Compliant Equipment", "Solar PV modules and inverters aligned with applicable technical & scheme norms."),
            ("ri-shield-check-line", "Technical Installation Quality", "Secure frames, surge protection, earthing, and neat conduit routing."),
            ("ri-exchange-box-line", "Net Metering Coordination", "End-to-end support with utility inspection and bidirectional meter commissioning.")
        ],
        "specs": [
            ("Eligible Property Scope", "Domestic Residential Rooftops & Eligible Cooperative Housing Societies"),
            ("Scheme Awareness", "Guidance aligned with PM Surya Ghar norms (verify current official portal rules)"),
            ("Site Assessment Checks", "Roof Area, Orientation, Shading, Structural Condition & Meter Load"),
            ("Required Technical Scope", "Compliant PV Modules, Inverter, Mounting Frame, ACDB/DCDB & Earthing"),
            ("Documentation Support", "Assistance with application readiness, technical specs & commissioning papers"),
            ("Grid Integration", "Support for {discom_note}")
        ],
        "steps": [
            ("Eligibility & Bill Review", "Check domestic electricity consumer details, sanctioned load, and current scheme rules."),
            ("Rooftop Site Assessment", "Evaluate roof space, orientation, shading, and structural condition in {loc}."),
            ("Compliant System Design", "Plan kWp capacity and select scheme-compliant PV modules and inverter."),
            ("Documentation Preparation", "Organize required consumer, meter, and installation paperwork."),
            ("Professional Installation", "Install mounting structures, panels, inverter, cabling, and safety earthing."),
            ("Inspection & Commissioning", "Complete utility inspection, net meter activation, and commissioning records.")
        ],
        "faqs": [
            ("Who is eligible for subsidy solar system installation in {loc}?",
             "Eligibility depends on the active government scheme (such as PM Surya Ghar Muft Bijli Yojana), residential consumer category, permitted system capacity, and official portal guidelines. We help review current norms during your site evaluation."),
            ("How much central subsidy can residential rooftop solar qualify for?",
             "Under PM Surya Ghar norms, eligible residential installations may qualify for central financial assistance up to ₹78,000 depending on installed kW capacity and official rules in effect at the time of application."),
            ("Do subsidy solar installations still require net metering in {loc}?",
             "Yes. Grid-tied residential subsidy installations require net metering approval and inspection. We support {discom_note}."),
            ("Does ConfiEra ensure high engineering quality on subsidy projects in {loc}?",
             "Yes. Every installation receives full site evaluation, wind-safe mounting, proper earthing, electrical protection, and post-installation support from our {loc} service team.")
        ]
    },
    {
        "slug": "industrial-rooftop-solar",
        "short_name": "Industrial Rooftop Solar",
        "icon": "ri-home-gear-line",
        "image": "assets/images/services/image-3.png",
        "badge_text": "Factory Sheds, Tin Roofs & GI Structures",
        "h1_tpl": "Industrial Rooftop Solar in {loc}",
        "meta_title_tpl": "Industrial Rooftop Solar in {loc} | ConfiEra PowerTech",
        "meta_desc_tpl": "Industrial rooftop solar for factory sheds, tin roofs and warehouses in {loc}. Engineered GI structures, safe installation and lower power bills.",
        "keywords_tpl": "industrial rooftop solar {loc}, solar for factory roof {loc}, tin shed solar installation {loc}, GI structure solar {loc}, rooftop solar for warehouses {loc}",
        "img_alt_tpl": "Solar panels installed on an industrial tin shed roof in {loc}",
        "h2_tpl": "Industrial Rooftop Solar & Shed Systems in <span>{loc}</span>",
        "lead_tpl": "ConfiEra PowerTech Solutions Pvt Ltd delivers engineered industrial rooftop solar in {loc} for factory sheds, tin roofs, manufacturing units, and warehouses — transforming unused industrial roof spans into reliable on-site clean power.",
        "what_is_title": "Engineering Solar for Industrial Tin Sheds & Roofs",
        "what_is_p1": "Industrial rooftop solar integrates Photovoltaic modules onto factory or warehouse roofs via specialized mounting structures, feeding generated electricity directly into the facility's electrical distribution network.",
        "what_is_p2_tpl": "Because industrial sheds vary widely in purlin spacing, sheet profile, structural age, and wind exposure, a rigorous technical roof audit in {loc} is essential before finalizing GI mounting hardware and array layout.",
        "properties": [
            "Trapezoidal & standing-seam metal tin sheds",
            "Pre-engineered building (PEB) factory roofs",
            "Large logistics & storage warehouse roofs",
            "RCC industrial building terraces",
            "Workshops, foundries & assembly sheds",
            "Multi-bay manufacturing unit rooftops"
        ],
        "tech_sections": [
            {
                "title_tpl": "Industrial Roof Structural & Layout Audit in {loc}",
                "body_tpl": "Our engineers inspect roof dimensions, purlin/truss framing, sheet material, wind uplift factors, skylight/exhaust placement, shading, maintenance walkways, cable tray routing, and inverter room proximity across {loc}."
            },
            {
                "title_tpl": "Safe Mounting, Walkways & Preventive Maintenance",
                "body_tpl": "{engineering_note} Dedicated maintenance walkways, corrosion-resistant GI/aluminum mounting rails, waterproof fasteners, and compliant electrical protection keep the roof leak-free and safe to service."
            }
        ],
        "features": [
            ("ri-layout-grid-line", "Zero Extra Land Needed", "Generates substantial power directly on existing factory and warehouse roofs."),
            ("ri-shield-line", "Sheet & Truss Safe", "GI/aluminum structures matched to trapezoidal, standing-seam, or RCC roofs."),
            ("ri-windy-line", "Wind & Weather Audited", "Fastening, row spacing, and uplift resistance engineered for industrial spans."),
            ("ri-walk-line", "Service Walkways Built-In", "Safe access paths designed for periodic cleaning and electrical inspection.")
        ],
        "specs": [
            ("Roof Types Supported", "Metal Tin Sheds, Standing-Seam PEB Roofs & Industrial RCC Slabs"),
            ("Mounting Hardware", "Engineered GI / Anodized Aluminum Structures with Leak-Proof Fastening"),
            ("Roof Audit Factors", "Roof Size, Purlin Spacing, Sheet Age, Wind Load, Shading & Access"),
            ("Electrical Integration", "String Inverters, DC/AC Cable Trays, Combiner Protection & Earthing"),
            ("Regulatory & Grid", "Support for {discom_note}"),
            ("Post-Install Care", "Scheduled industrial array cleaning, thermal checks & O&M support")
        ],
        "steps": [
            ("Structural & Roof Survey", "Inspect tin-shed sheets, purlin/truss strength, skylights, and roof access."),
            ("Energy & Load Review", "Match proposed rooftop solar kWp against daytime factory power consumption."),
            ("GI Structure & Array Design", "Engineer mounting rails, row spacing, walkways, and cable tray paths."),
            ("Equipment Procurement", "Supply PV modules, inverters, GI mounting systems, and protection panels."),
            ("Safe Shed Installation", "Install rails, panels, and inverters with minimal production interruption."),
            ("Testing & Commissioning", "Verify earthing, insulation, inverter performance, and grid synchronization.")
        ],
        "faqs": [
            ("Can tin or metal factory sheds in {loc} safely support rooftop solar panels?",
             "Yes, provided the roof trusses, purlins, and sheet condition pass our structural evaluation. We select shed-specific GI or non-penetrative mounting systems engineered for wind safety and waterproofing."),
            ("Why are maintenance walkways important on industrial rooftop solar plants?",
             "Clear walkways let technicians inspect inverters, junction boxes, and panels safely while avoiding foot traffic damage on metal roof sheets."),
            ("How do you decide how many solar panels to put on a warehouse roof in {loc}?",
             "We size the plant based on actual electricity consumption, sanctioned load, roof structural capacity, shading from vents/skylights, and utility regulations — not just raw square footage."),
            ("Does ConfiEra service industrial rooftops across {loc}?",
             "Yes. ConfiEra PowerTech is {hq_note}, and we deliver turnkey industrial rooftop solar and ongoing O&M across {loc}.")
        ]
    },
    {
        "slug": "industrial-solar-power-plant",
        "short_name": "Industrial Solar Power Plant",
        "icon": "ri-sun-line",
        "image": "assets/IMG_20240113_151339.jpg",
        "badge_text": "Large-Scale Rooftop & Captive Solar Plants",
        "h1_tpl": "Industrial Solar Power Plant in {loc}",
        "meta_title_tpl": "Industrial Solar Power Plant in {loc} | ConfiEra PowerTech",
        "meta_desc_tpl": "Large-scale industrial solar power plants in {loc}, from feasibility study and design to commissioning. Reduce grid dependence and stabilise industrial energy costs.",
        "keywords_tpl": "industrial solar power plant {loc}, captive solar power plant {loc}, large solar plant {region}, MW scale solar plant {loc}, industrial solar EPC {loc}",
        "img_alt_tpl": "Large industrial solar power plant with rows of panels in {loc}",
        "h2_tpl": "Large-Scale Industrial Solar Power Plants in <span>{loc}</span>",
        "lead_tpl": "ConfiEra PowerTech Solutions Pvt Ltd designs and builds industrial solar power plants in {loc} for manufacturing complexes, warehouses, and industrial enterprises seeking reliable on-site or captive clean electricity.",
        "what_is_title": "What Is an Industrial Solar Power Plant?",
        "what_is_p1": "An industrial solar power plant is a high-capacity photovoltaic power generation station engineered specifically for heavy industrial energy loads — integrating large PV module arrays, industrial inverters, multi-cabinet protection, earthing grids, and monitoring systems.",
        "what_is_p2_tpl": "Depending on site availability in {loc} and adjacent industrial corridors, plants may be configured across expansive industrial rooftops or suitable open land as ground-mounted arrays after a formal feasibility study.",
        "properties": [
            "Large manufacturing plants & production hubs",
            "High-tension (HT) industrial power consumers",
            "Multi-building industrial complexes & warehouses",
            "Captive rooftop & ground-mounted solar plants",
            "Continuous-process industrial facilities",
            "Industrial parks & logistics hubs"
        ],
        "tech_sections": [
            {
                "title_tpl": "Feasibility Study, Engineering & Ground/Roof Options in {loc}",
                "body_tpl": "Every industrial solar power plant starts with a technical feasibility study examining electricity consumption, connected load, roof vs. land availability, structural condition, inverter architecture, cable routing, and safety standards. {engineering_note}"
            },
            {
                "title_tpl": "Full Industrial EPC & Commissioning Rigor",
                "body_tpl": "Our industrial EPC model unites engineering design, Tier-1 procurement, precision mechanical erection, multi-cabinet electrical tie-in, insulation & protection testing, and long-term plant O&M under a single accountable team."
            }
        ],
        "features": [
            ("ri-compass-3-line", "Feasibility-First Approach", "Every plant is validated technically for load, structure, and grid compliance."),
            ("ri-stack-line", "Scalable kW to MW Architecture", "Engineered cleanly for large rooftops as well as ground-mounted industrial sites."),
            ("ri-shield-flash-line", "Industrial Protection & Earthing", "Multi-cabinet AC/DC switchgear, surge arrestors, and comprehensive earthing."),
            ("ri-tools-line", "Testing & AMC Lifecycle Care", "Thorough commissioning tests plus preventive O&M for sustained yield.")
        ],
        "specs": [
            ("Plant Configurations", "Large-Scale Industrial Rooftop & Ground-Mounted Captive Solar Plants"),
            ("Feasibility Inputs", "Connected Load, kWh Profile, Roof/Land Survey & Switchgear Capacity"),
            ("Major Plant Equipment", "PV Modules, Industrial Inverters, Structures, DC/AC Cables & Control Panels"),
            ("Safety & Control", "Multi-Cabinet Protection, Earthing Grid, Isolators & Plant Monitoring"),
            ("Regulatory Readiness", "Support for {discom_note}"),
            ("Execution Track Record", "Backed by 10+ years experience, 700+ installations & 17 MW capacity")
        ],
        "steps": [
            ("Feasibility & Load Study", "Analyze industrial consumption, tariff structure, connected load, and site potential."),
            ("Site & Structural Survey", "Assess roof trusses or land topography, shading, and substation proximity."),
            ("Detailed Plant Engineering", "Design array layout, inverter architecture, protection cabinets, and earthing."),
            ("Tier-1 Procurement", "Source industrial-grade PV modules, inverters, structures, and switchgear."),
            ("Plant Construction", "Execute mechanical erection, cabling, electrical tie-in, and safety systems."),
            ("Testing & Commissioning", "Complete full pre-commissioning inspection, synchronization, and plant handover.")
        ],
        "faqs": [
            ("What does ConfiEra evaluate during an industrial solar power plant feasibility study in {loc}?",
             "We review electricity consumption, connected electrical load, usable rooftop or land area, structural strength, shading, solar orientation, existing switchgear, inverter placement, cable routing, and safety requirements."),
            ("Can an industrial solar power plant be installed on land instead of a roof?",
             "Yes. When suitable open land is available, we engineer ground-mounted industrial solar plants following soil, structural, electrical, and maintenance-access assessments."),
            ("What equipment is included in a complete industrial solar power plant?",
             "A complete plant typically includes Solar PV modules, industrial inverters, engineered mounting structures, DC and AC cables, multi-cabinet protection switchgear, grounding/earthing systems, and monitoring controls."),
            ("How experienced is ConfiEra in executing large industrial solar projects?",
             "ConfiEra PowerTech Solutions Pvt Ltd brings 10+ years of Solar EPC experience, 700+ executed installations, and 17 MW of commissioned capacity across Pune, PCMC, Mumbai, and Maharashtra.")
        ]
    }
]


def fmt(text, loc):
    return text.format(
        loc=loc["name"],
        region=loc["region"],
        hq_note=loc["hq_note"],
        property_context=loc["property_context"],
        engineering_note=loc["engineering_note"],
        local_sectors=loc["local_sectors"],
        discom_note=loc["discom_note"]
    )


def build_schema(svc, loc, canonical_url, meta_title, meta_desc, faqs):
    loc_url = f"https://confierapowertech.com/locations/{loc['slug']}.html"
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
            "@id": f"{canonical_url}#webpage",
            "url": canonical_url,
            "name": meta_title,
            "description": meta_desc,
            "isPartOf": {
                "@id": "https://confierapowertech.com/#organization"
            },
            "inLanguage": "en-IN"
        },
        {
            "@type": "Service",
            "name": f"{svc['short_name']} in {loc['name']}",
            "serviceType": svc["short_name"],
            "description": meta_desc,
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
                    "name": "Services",
                    "item": "https://confierapowertech.com/service.html"
                },
                {
                    "@type": "ListItem",
                    "position": 3,
                    "name": f"Solar Services in {loc['name']}",
                    "item": loc_url
                },
                {
                    "@type": "ListItem",
                    "position": 4,
                    "name": f"{svc['short_name']} in {loc['name']}",
                    "item": canonical_url
                }
            ]
        },
        {
            "@type": "FAQPage",
            "mainEntity": [
                {
                    "@type": "Question",
                    "name": q,
                    "acceptedAnswer": {
                        "@type": "Answer",
                        "text": a
                    }
                }
                for q, a in faqs
            ]
        }
    ]
    return json.dumps({"@context": "https://schema.org", "@graph": graph}, indent=6, ensure_ascii=False)


def render_service_location_page(svc, loc):
    filename = f"{svc['slug']}-{loc['slug']}.html"
    canonical = f"https://confierapowertech.com/services/{filename}"
    meta_title = fmt(svc["meta_title_tpl"], loc)
    meta_desc = fmt(svc["meta_desc_tpl"], loc)
    meta_keywords = fmt(svc["keywords_tpl"], loc)
    h1_text = fmt(svc["h1_tpl"], loc)
    h2_html = fmt(svc["h2_tpl"], loc)
    img_alt = fmt(svc["img_alt_tpl"], loc)
    lead_text = fmt(svc["lead_tpl"], loc)
    what_is_title = fmt(svc["what_is_title"], loc)
    what_is_p1 = fmt(svc["what_is_p1"], loc)
    what_is_p2 = fmt(svc["what_is_p2_tpl"], loc)

    faqs = [(fmt(q, loc), fmt(a, loc)) for q, a in svc["faqs"]]
    schema_str = build_schema(svc, loc, canonical, meta_title, meta_desc, faqs)

    prop_items_html = "\n".join(
        f'                            <li><i class="ri-checkbox-circle-fill"></i><span>{p}</span></li>'
        for p in svc["properties"]
    )

    tech_sections_html = "\n".join(
        f"""                        <h3>{fmt(sec['title_tpl'], loc)}</h3>
                        <p>{fmt(sec['body_tpl'], loc)}</p>"""
        for sec in svc["tech_sections"]
    )

    features_html = "\n".join(
        f"""                            <div class="service-feature-card">
                                <div class="icon-wrap">
                                    <i class="{icon}"></i>
                                </div>
                                <h5>{fmt(title, loc)}</h5>
                                <p>{fmt(desc, loc)}</p>
                            </div>"""
        for icon, title, desc in svc["features"]
    )

    specs_rows_html = "\n".join(
        f"""                                <tr>
                                    <td>{k}</td>
                                    <td>{fmt(v, loc)}</td>
                                </tr>"""
        for k, v in svc["specs"]
    )

    steps_html = "\n".join(
        f"""                            <div class="service-step-item">
                                <div class="step-badge">{idx}</div>
                                <div>
                                    <h5>{title}</h5>
                                    <p>{fmt(desc, loc)}</p>
                                </div>
                            </div>"""
        for idx, (title, desc) in enumerate(svc["steps"], start=1)
    )

    sidebar_services_html = "\n".join(
        f"""                                    <li>
                                        <a href="{s['slug']}-{loc['slug']}.html"{' class="active"' if s['slug'] == svc['slug'] else ''}>
                                            <span><i class="{s['icon']} nav-svc-icon"></i> {s['short_name']} in {loc['name']}</span>
                                            <i class="ri-arrow-right-s-line"></i>
                                        </a>
                                    </li>"""
        for s in SERVICES
    )

    other_locs_pills_html = "\n".join(
        f'                    <a href="{svc["slug"]}-{other["slug"]}.html" class="loc-svc-pill{" loc-svc-pill-active" if other["slug"] == loc["slug"] else ""}"><i class="ri-map-pin-2-line"></i> {svc["short_name"]} in {other["name"]}</a>'
        for other in LOCATIONS
    )

    faq_items_html = "\n".join(
        f"""                            <div class="faq-item fade_down">
                                <div class="faq-question">
                                    <p>{q}</p>
                                    <div class="closed-data">
                                        <img src="../assets/images/faq/plus.png" alt="Open FAQ" class="data-open-faq">
                                        <img src="../assets/images/faq/close-plus.png" alt="Close FAQ" class="data-close-faq">
                                    </div>
                                </div>
                                <div class="line-faq"></div>
                                <div class="faq-answer">{a}</div>
                            </div>"""
        for q, a in faqs
    )

    html = f"""<!DOCTYPE html>
<html lang="en">

<head>
    <meta charset="UTF-8">
    <link rel="shortcut icon" href="../assets/confiera-powertech-only-logo.png" type="image/x-icon">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <meta name="google-site-verification" content="qe7cig2px53aKU_KDNvAuEquLdTioA5a8a3h0toDW_Q">
    <title>{meta_title}</title>
    <meta name="description" content="{meta_desc}">
    <meta name="keywords" content="{meta_keywords}">
    <meta name="robots" content="index, follow">
    <link rel="canonical" href="{canonical}">

    <!-- Open Graph / Facebook -->
    <meta property="og:type" content="website">
    <meta property="og:url" content="{canonical}">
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
    <link rel="stylesheet" href="../assets/css/bootstrap.min.css">
    <link rel="stylesheet" href="../assets/css/magnific-popup.css">
    <link rel="stylesheet" href="../assets/css/slick.css">
    <link rel="stylesheet" href="../assets/css/style.css">
    <link rel="stylesheet" href="../assets/css/media.css">

    <!-- Service-Location Page Styles & Contrast Fixes -->
    <style>
        .service-detail-wrap p strong,
        .service-detail-wrap li strong {{
            color: #10271D;
        }}
        .sidebar-contact-box strong {{
            color: #FFFFFF;
        }}
        .svc-checklist {{
            list-style: none;
            padding: 0;
            margin: 16px 0 28px;
            display: grid;
            grid-template-columns: repeat(2, minmax(0, 1fr));
            gap: 12px 20px;
        }}
        .svc-checklist li {{
            display: flex;
            align-items: flex-start;
            gap: 10px;
            padding: 12px 14px;
            background: #F7FAF4;
            border: 1px solid #E1EFE0;
            border-radius: 12px;
            font-size: 14.5px;
            font-weight: 600;
            color: #10271D;
            line-height: 1.45;
        }}
        .svc-checklist li i {{
            color: #3E8210;
            font-size: 18px;
            flex-shrink: 0;
            margin-top: 1px;
        }}
        .loc-hub-card {{
            display: flex;
            align-items: center;
            justify-content: space-between;
            gap: 12px;
            padding: 14px 18px;
            border-radius: 12px;
            background: #10271D;
            color: #FFFFFF !important;
            font-size: 15px;
            font-weight: 700;
            text-decoration: none !important;
            margin-top: 16px;
            transition: all 0.25s ease;
        }}
        .loc-hub-card:hover {{
            background: #3E8210;
            transform: translateY(-2px);
        }}
        .loc-hub-card i {{
            color: #9FD456;
            font-size: 18px;
        }}
        .loc-svc-directory-section {{
            padding: 55px 0;
            background: #F7FAF4;
            border-top: 1px solid #E1EFE0;
            border-bottom: 1px solid #E1EFE0;
        }}
        .loc-svc-pills {{
            display: flex;
            flex-wrap: wrap;
            justify-content: center;
            gap: 12px;
            margin-top: 28px;
        }}
        .loc-svc-pill {{
            display: inline-flex;
            align-items: center;
            gap: 8px;
            padding: 11px 20px;
            border-radius: 50px;
            background: #FFFFFF;
            border: 1px solid #DCE6D5;
            color: #10271D;
            font-size: 14.5px;
            font-weight: 600;
            text-decoration: none;
            transition: all 0.25s ease;
        }}
        .loc-svc-pill i {{
            color: #3E8210;
            font-size: 16px;
        }}
        .loc-svc-pill:hover,
        .loc-svc-pill.loc-svc-pill-active {{
            background: #3E8210;
            border-color: #3E8210;
            color: #FFFFFF;
            transform: translateY(-2px);
        }}
        .loc-svc-pill:hover i,
        .loc-svc-pill.loc-svc-pill-active i {{
            color: #9FD456;
        }}
        @media (max-width: 767px) {{
            .svc-checklist {{
                grid-template-columns: 1fr;
            }}
            .loc-svc-pill {{
                padding: 9px 15px;
                font-size: 13.5px;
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
                        <a href="../service.html" class="navbar-anchor active">Services <i class="ri-arrow-down-s-line"></i></a>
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
                                <a href="../locations/{loc['slug']}.html" class="anchor-design" style="color: #3E8210; font-weight: 700;">All Solar Services in {loc['name']} <i class="ri-arrow-right-line"></i></a>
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
                    <button class="close-btn">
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
                            <p class="text-menu" style="color: #9FD456;">Services</p>
                            <i class="ri-arrow-down-s-line" style="font-size: 22px; color: #9FD456;"></i>
                        </a>
                        <ul class="under-menu-li">
                            <li><a href="../service-residential.html" class="ander-li-achor">Residential &amp; Society Solar</a></li>
                            <li><a href="../service-commercial.html" class="ander-li-achor">Commercial Solar</a></li>
                            <li><a href="../service-industrial.html" class="ander-li-achor">Industrial Solar</a></li>
                            <li><a href="../service-institutional.html" class="ander-li-achor">Institutional Solar</a></li>
                            <li><a href="../service-ground-mounted.html" class="ander-li-achor">Ground-Mounted Solar</a></li>
                            <li><a href="../service-om-amc.html" class="ander-li-achor">Solar O&amp;M / AMC</a></li>
                            <li><a href="../locations/{loc['slug']}.html" class="ander-li-achor" style="color: #9FD456;">{loc['name']} Solar Hub &rarr;</a></li>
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
                    <a href="tel:+919156171235" class="call-data-left">+91 9156171235</a>
                    <a href="tel:+919096251235" class="call-data-left" style="display:block; margin-top:4px;">+91 9096251235</a>
                </div>
                <div class="design-call-left">
                    <p>Email</p>
                    <a href="mailto:sales@confierapowertech.com" class="call-data-left">sales@confierapowertech.com</a>
                </div>
                <div class="design-call-left">
                    <p>Head Office Address</p>
                    <a href="https://surl.lt/oxhddu" target="_blank" class="call-data-left">Sadgurukrupa bldg, Gurudatta housing society, Near Kalewadi phata, Rahatni, Pune - 411017</a>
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
                    <a href="tel:+919156171235" class="call-data">+91 9156171235</a>
                    <a href="tel:+919096251235" class="call-data" style="display:block; margin-top:4px;">+91 9096251235</a>
                </div>
                <div class="design-call">
                    <p>Email</p>
                    <a href="mailto:sales@confierapowertech.com" class="call-data">sales@confierapowertech.com</a>
                </div>
                <div class="design-call">
                    <p>Head Office Address</p>
                    <a href="https://surl.lt/oxhddu" target="_blank" class="call-data">Sadgurukrupa bldg, Gurudatta housing society, Near Kalewadi phata, Rahatni, Pune - 411017</a>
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
        <!-- ========================= [ Hero Section Start ] ========================= -->
        <div class="bg-container hero-data-bottom">
            <div class="services-home-hero desck-about">
                <div class="title-of-hero">
                    <h1 style="font-size: 38px; font-weight: 800; line-height: 48px; color: #FFF; margin: 0 0 8px;">{h1_text}</h1>
                    <span><a href="../index.html">Home</a> - <a href="../service.html">Services</a> - <a href="../locations/{loc['slug']}.html">{loc['name']}</a> - {svc['short_name']}</span>
                </div>
            </div>
        </div>
        <!-- ========================= [ Hero Section Exit ] ========================= -->

        <!-- ========================= [ Service Detail Content Start ] ========================= -->
        <section class="service-detail-wrap">
            <div class="container">
                <div class="row">
                    <!-- Main Content Left Column -->
                    <div class="col-xl-8 col-lg-8 col-md-12">
                        <div class="service-main-image zoom_in">
                            <img src="../{svc['image']}" alt="{img_alt}">
                            <div class="service-badge-overlay">
                                <i class="{svc['icon']}"></i> {svc['badge_text']}
                            </div>
                        </div>

                        <div class="box-data-design mb-2">
                            <div class="dot-data"></div>
                            <p class="title-font">{svc['short_name']} in {loc['region']}</p>
                        </div>
                        <h2 class="service-heading">{h2_html}</h2>
                        <p class="service-subheading">{lead_text}</p>

                        <h3>{what_is_title}</h3>
                        <p>{what_is_p1}</p>
                        <p>{what_is_p2}</p>

                        <h3>Suitable Properties in {loc['name']}</h3>
                        <ul class="svc-checklist">
{prop_items_html}
                        </ul>

{tech_sections_html}

                        <h3>Key Benefits With ConfiEra PowerTech</h3>
                        <div class="service-feature-grid">
{features_html}
                        </div>

                        <h3>Technical Scope &amp; Deliverables in {loc['name']}</h3>
                        <table class="service-spec-table">
                            <tbody>
{specs_rows_html}
                            </tbody>
                        </table>

                        <h3>Our 6-Step Execution Process in {loc['name']}</h3>
                        <div class="service-steps-list">
{steps_html}
                        </div>

                        <h3>Why Choose ConfiEra PowerTech in {loc['name']}?</h3>
                        <p>
                            Backed by <strong>10+ years of experience</strong>, <strong>700+ executed projects</strong>, and <strong>17 MW of installed solar capacity</strong>, <strong>ConfiEra PowerTech Solutions Pvt Ltd</strong> ({loc['hq_note']}) handles everything from feasibility and engineering to procurement, installation, testing, commissioning, and O&amp;M for clients across {loc['name']}.
                        </p>
                    </div>

                    <!-- Right Sidebar -->
                    <div class="col-xl-4 col-lg-4 col-md-12">
                        <div class="service-sidebar">
                            <!-- All 10 SEO Services for This Location -->
                            <div class="sidebar-widget">
                                <h4 class="sidebar-widget-title">Solar Services in {loc['name']}</h4>
                                <ul class="service-nav-list">
{sidebar_services_html}
                                </ul>
                                <a href="../locations/{loc['slug']}.html" class="loc-hub-card">
                                    <span><i class="ri-map-pin-2-fill"></i> Explore {loc['name']} Solar Hub</span>
                                    <i class="ri-arrow-right-line"></i>
                                </a>
                            </div>

                            <!-- Helpline Contact Widget -->
                            <div class="sidebar-contact-box">
                                <i class="ri-customer-service-2-line phone-icon"></i>
                                <h4>Book a Site Survey in {loc['name']}</h4>
                                <p class="mb-3">Speak with our solar engineers for a custom roof assessment, load review, and technical proposal in {loc['name']}.</p>
                                <a href="tel:+919156171235" class="phone-link">+91 9156171235</a>
                                <a href="tel:+919096251235" class="phone-link mt-1">+91 9096251235</a>
                                <p style="font-size: 13px; color: #CDE8A5; margin-top: 15px; margin-bottom: 20px;">
                                    <strong>Confidence in Every Unit of Power</strong><br>10+ Years | 700+ Projects | 17 MW Capacity
                                </p>
                                <a href="../contact.html" class="button-design" style="background: #FFF; color: #2B570B; justify-content: center; width: 100%; border-radius: 8px;">
                                    <span class="btn-text">Request Free Consultation</span>
                                </a>
                            </div>
                        </div>
                    </div>
                </div>
            </div>
        </section>
        <!-- ========================= [ Service Detail Content Exit ] ========================= -->

        <!-- ========================= [ Same Service Across All Locations Start ] ========================= -->
        <section class="loc-svc-directory-section">
            <div class="container">
                <div class="success-detail fade_down">
                    <div class="box-data-design">
                        <div class="dot-data"></div>
                        <p class="title-font">Service Locations</p>
                    </div>
                    <h2 class="title-about">
                        {svc['short_name']} Across <span>Pune, PCMC &amp; Mumbai</span>
                    </h2>
                    <p class="tile-data-about text-center why-choose-desc" style="max-width: 820px; margin: 15px auto 0 auto;">
                        Explore dedicated {svc['short_name']} engineering and installation coverage across all nine service locations:
                    </p>
                </div>
                <div class="loc-svc-pills fade_down">
{other_locs_pills_html}
                </div>
            </div>
        </section>
        <!-- ========================= [ Same Service Across All Locations Exit ] ========================= -->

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
                        <h2 class="title-about data-flow fade_down">
                            {svc['short_name']} in {loc['name']} <span>FAQs</span>
                        </h2>
                    </div>
                    <div class="col-xl-7 col-lg-7 col-md-12">
                        <div class="faq-container">
{faq_items_html}
                        </div>
                    </div>
                </div>
            </div>
        </div>
        <!-- ========================= [ FAQ Section Exit ] ========================= -->

        <!-- ========================= [ Footer Section Start ] ========================= -->
        <div class="footer" id="footer">
            <div class="container">
                <div class="footer-appointment-data zoom_in">
                    <div class="row align-items-center footer-top">
                        <div class="col-lg-6 col-md-12">
                            <div class="data-footer-left-appoint">
                                <p class="left-apooitn">Schedule Consultation</p>
                                <h3 class="last-title"><span>Looking For Experts</span> in <span class="dotter">Solar Energy?</span></h3>
                                <p class="last-desc">
                                    Get custom solar engineering, rooftop EPC, and net metering solutions tailored to your property in {loc['name']}.
                                </p>
                                <a href="tel:+919156171235" class="last-btn">
                                    <img src="../assets/images/footer/call.png" alt="call" loading="lazy">
                                    <div class="tele-data">
                                        <span>Talk To Us</span>
                                        <p>+91 9156171235</p>
                                    </div>
                                </a>
                            </div>
                        </div>
                        <div class="col-lg-6 col-md-12">
                            <div class="last-image-data">
                                <img src="../assets/imagess/DSC00008.JPG" alt="Solar EPC plant by ConfiEra PowerTech Solutions" loading="lazy">
                            </div>
                        </div>
                    </div>
                </div>
                <div class="footer-main justify-content-between align-items-start row">
                    <div class="col-xl-4 col-lg-6 col-md-6 col-sm-12">
                        <div class="left-main-footer">
                            <a href="../index.html" class="logo-data">
                                <img src="../assets/confiera-powertech-full-logo.png" alt="ConfiEra PowerTech Solutions Pvt Ltd" loading="lazy">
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
                    <div class="col-xl-4 col-lg-6 col-md-6 col-sm-12">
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
                                            <a href="../index.html">Home</a>
                                        </li>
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
                                            <a href="../locations/{loc['slug']}.html">{loc['name']} Solar Hub</a>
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
                                    <img src="../assets/images/footer/call-data.svg" alt="call" loading="lazy">
                                    <p>+91 9156171235 / +91 9096251235</p>
                                </a>
                                <a href="mailto:sales@confierapowertech.com" class="data-flex-footer">
                                    <img src="../assets/images/footer/mail-data.svg" alt="email" loading="lazy">
                                    <p>sales@confierapowertech.com</p>
                                </a>
                                <a href="https://surl.lt/oxhddu" target="_blank" class="data-flex-footer">
                                    <img src="../assets/images/footer/location-data.svg" alt="location" loading="lazy">
                                    <p>Sadgurukrupa bldg, Gurudatta Soc, Near Kalewadi Phata, Rahatni, Pune - 411017</p>
                                </a>
                            </div>
                            <a href="../contact.html" class="data-appoint">
                                <p>Get Solar Quote</p>
                                <img src="../assets/images/footer/trac.png" alt="Get Solar Quote" loading="lazy">
                            </a>
                        </div>
                    </div>
                </div>
                <div class="copy-right">
                    <p class="dato-copy">© 2026 <a href="../index.html">ConfiEra PowerTech Solutions Pvt Ltd</a>. All Rights Reserved. <span style="display:block; font-size:12px; opacity:0.85; margin-top:4px;">CIN: U35105PN2026PTC256131 | GST: 27AANCC8791J1ZU | PAN: AANCC8791J | TAN: PNEC22739D</span></p>
                    <div class="data-bottm-text">
                        <p>Designed &amp; Developed by <a href="https://www.hindustandigitalservices.com/" target="_blank"><img src="../assets/hds-logo.png" alt="Hindustan Digital Services" loading="lazy"></a></p>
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
    <!-- ====================== [ Scripts ] ========================= -->
    <script src="../assets/js/jquery.min.js"></script>
    <script src="../assets/js/bootstrap.bundle.min.js"></script>
    <script src="../assets/js/gsap.min.js"></script>
    <script src="../assets/js/jquery-ui.min.js"></script>
    <script src="../assets/js/jquery-migrate-1.2.1.min.js"></script>
    <script src="../assets/js/three.min.js"></script>
    <script src="../assets/js/hoverEffect_ca7gnr.js"></script>
    <script src="../assets/js/jquery.magnific-popup.js"></script>
    <script src="../assets/js/Observer.min.js"></script>
    <script src="../assets/js/slick.min.js"></script>
    <script src="../assets/js/script.js"></script>
</body>

</html>
"""
    return filename, html


def inject_services_directory_into_location(loc):
    """Idempotently injects a clean 10-service directory into locations/<loc>.html."""
    loc_path = os.path.join(LOCATIONS_DIR, f"{loc['slug']}.html")
    if not os.path.isfile(loc_path):
        raise FileNotFoundError(f"Location file not found: {loc_path}")

    txt = open(loc_path, "r", encoding="utf-8").read()

    # Remove any previous injected block cleanly
    txt = re.sub(
        r"\s*<!-- \[ Location SEO Services Directory Start \] -->.*?<!-- \[ Location SEO Services Directory Exit \] -->",
        "",
        txt,
        flags=re.DOTALL
    )

    pills = "\n".join(
        f'                    <a href="../services/{svc["slug"]}-{loc["slug"]}.html" class="location-pill-link"><i class="{svc["icon"]}"></i> {svc["short_name"]} in {loc["name"]}</a>'
        for svc in SERVICES
    )

    block = f"""        <!-- [ Location SEO Services Directory Start ] -->
        <section class="work-data about-data location-coverage-section" style="padding-top: 40px; padding-bottom: 50px;">
            <div class="container">
                <div class="success-detail fade_down">
                    <div class="box-data-design">
                        <div class="dot-data"></div>
                        <p class="title-font">Specialized Services in {loc['name']}</p>
                    </div>
                    <h2 class="title-about">
                        All Solar Services in <span>{loc['name']}</span>
                    </h2>
                    <p class="tile-data-about text-center why-choose-desc" style="max-width: 820px; margin: 15px auto 0 auto;">
                        Explore dedicated solar engineering, installation, subsidy, hybrid, commercial, and industrial service pages for {loc['name']}:
                    </p>
                </div>
                <div class="location-pills-grid fade_down">
{pills}
                </div>
            </div>
        </section>
        <!-- [ Location SEO Services Directory Exit ] -->"""

    anchor = "<!-- ========================= [ Services Section Exit ] ========================= -->"
    if anchor not in txt:
        raise ValueError(f"Anchor not found in {loc_path}")

    txt = txt.replace(anchor, f"{anchor}\n{block}", 1)
    open(loc_path, "w", encoding="utf-8").write(txt)


def update_sitemap(generated_filenames):
    sitemap_path = os.path.join(BASE_DIR, "sitemap.xml")
    tree = ET.parse(sitemap_path)
    root = tree.getroot()
    ns_uri = "http://www.sitemaps.org/schemas/sitemap/0.9"
    ns = {"sm": ns_uri}

    existing_urls = []
    for url_el in root.findall("sm:url", ns):
        loc_el = url_el.find("sm:loc", ns)
        if loc_el is not None and loc_el.text:
            u = loc_el.text.strip()
            # Keep root and /locations/ URLs; replace /services/ entries cleanly
            if "/services/" not in u:
                lastmod_el = url_el.find("sm:lastmod", ns)
                changefreq_el = url_el.find("sm:changefreq", ns)
                priority_el = url_el.find("sm:priority", ns)
                existing_urls.append((
                    u,
                    lastmod_el.text.strip() if lastmod_el is not None and lastmod_el.text else LASTMOD_DATE,
                    changefreq_el.text.strip() if changefreq_el is not None and changefreq_el.text else "weekly",
                    priority_el.text.strip() if priority_el is not None and priority_el.text else "0.8"
                ))

    all_entries = list(existing_urls)
    for fname in generated_filenames:
        all_entries.append((
            f"https://confierapowertech.com/services/{fname}",
            LASTMOD_DATE,
            "weekly",
            "0.80"
        ))

    lines = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for u, lm, cf, pr in all_entries:
        lines.extend([
            "  <url>",
            f"    <loc>{u}</loc>",
            f"    <lastmod>{lm}</lastmod>",
            f"    <changefreq>{cf}</changefreq>",
            f"    <priority>{pr}</priority>",
            "  </url>"
        ])
    lines.append("</urlset>")
    open(sitemap_path, "w", encoding="utf-8").write("\n".join(lines) + "\n")


def main():
    generated = []
    for svc in SERVICES:
        for loc in LOCATIONS:
            fname, html = render_service_location_page(svc, loc)
            out_path = os.path.join(SERVICES_DIR, fname)
            open(out_path, "w", encoding="utf-8").write(html)
            generated.append(fname)

    for loc in LOCATIONS:
        inject_services_directory_into_location(loc)

    update_sitemap(generated)
    print(f"Generated {len(generated)} service-location pages in {SERVICES_DIR}")
    print(f"Updated {len(LOCATIONS)} location hub pages in {LOCATIONS_DIR}")
    print("Updated sitemap.xml cleanly.")


if __name__ == "__main__":
    main()
