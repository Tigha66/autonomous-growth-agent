#!/usr/bin/env python3
"""
Autonomous Growth Agent - Website Generation Module

Generates custom website previews for qualified businesses.
"""

import json
import os
import random
from pathlib import Path
from datetime import datetime

# Load configuration
with open('config.json', 'r') as f:
    config = json.load(f)

def generate_website_for_lead(lead):
    """Generate a custom website for a lead business."""
    
    import random  # Add import for use in the function
    
    # Create business-specific content
    business_type = lead['category'].lower()
    business_name = lead['business_name']
    city = lead['city']
    state = lead['state']
    
    # Map business types to appropriate headlines and services
    headlines = {
        'plumbers': f'Expert Plumbing Services in {city}',
        'electricians': f'Professional Electrical Services in {city}',
        'landscapers': f'Landscape Design & Maintenance in {city}',
        'cleaners': f'Premium Cleaning Services in {city}',
        'roofers': f'Reliable Roofing Services in {city}',
        'auto shops': f'Trustworthy Auto Repair in {city}',
        'salons': f'Professional Beauty Services in {city}',
        'contractors': f'Quality Construction Services in {city}',
        'dentists': f'Caring Dental Services in {city}',
        'chiropractors': f'Professional Chiropractic Care in {city}'
    }
    
    services_descriptions = {
        'plumbers': [
            'Leak Repair', 'Pipe Replacement', 'Drain Cleaning', 'Water Heater Installation',
            'Emergency Plumbing', 'Fixture Installation', 'Sewer Line Services'
        ],
        'electricians': [
            'Electrical Panel Upgrades', 'Wiring Installation', 'Lighting Design',
            'Ceiling Fan Installation', 'Electrical Safety Inspections', 'Outlet Installation',
            'Surge Protection', 'Emergency Electrical Services'
        ],
        'landscapers': [
            'Landscape Design', 'Lawn Maintenance', 'Tree & Shrub Care',
            'Irrigation Systems', 'Hardscape Installation', 'Seasonal Cleanup',
            'Garden Installation', 'Landscape Lighting'
        ],
        'cleaners': [
            'Residential Cleaning', 'Commercial Cleaning', 'Move-In/Out Cleaning',
            'Deep Cleaning', 'Carpet Cleaning', 'Window Cleaning',
            'Office Cleaning', 'Specialty Cleaning'
        ]
    }
    
    # Get appropriate content
    headline = headlines.get(business_type, f'Professional {business_type.title()} Services in {city}')
    services = services_descriptions.get(business_type, [
        'Service 1', 'Service 2', 'Service 3', 'Service 4'
    ])
    
    # Generate testimonials based on review count and rating
    avg_rating = float(lead['rating'])
    review_count = int(lead['review_count'])
    
    # Create positive testimonials based on their actual rating
    testimonials = []
    for i in range(min(3, max(1, review_count // 20))):  # More reviews = more testimonials
        testimonial = random.choice([
            f"{business_name} did an excellent job on our project. Highly recommend!",
            f"The team was professional and completed the work on time.",
            f"Outstanding service, will definitely use again.",
            f"Very satisfied with the quality of work provided.",
            f"Great communication and attention to detail.",
            f"Professional, reliable, and affordable service."
        ])
        testimonials.append(testimonial)
    
    # Generate HTML for the website
    html_content = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{business_name} - {city} {state}</title>
    <style>
        * {{
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }}
        
        body {{
            font-family: 'Arial', sans-serif;
            line-height: 1.6;
            color: #333;
            background-color: #f8f9fa;
        }}
        
        .container {{
            max-width: 1200px;
            margin: 0 auto;
            padding: 20px;
        }}
        
        header {{
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 60px 20px;
            text-align: center;
            border-radius: 0 0 10px 10px;
            margin-bottom: 30px;
        }}
        
        .hero {{
            max-width: 800px;
            margin: 0 auto;
        }}
        
        .hero h1 {{
            font-size: 3rem;
            margin-bottom: 10px;
            font-weight: 700;
        }}
        
        .hero p {{
            font-size: 1.2rem;
            margin-bottom: 20px;
            opacity: 0.9;
        }}
        
        .stats {{
            display: flex;
            justify-content: center;
            gap: 30px;
            margin: 30px 0;
            flex-wrap: wrap;
        }}
        
        .stat {{
            text-align: center;
            padding: 15px;
        }}
        
        .stat .number {{
            font-size: 2.5rem;
            font-weight: bold;
            display: block;
        }}
        
        .stat .label {{
            font-size: 0.9rem;
            opacity: 0.8;
        }}
        
        .content-section {{
            background: white;
            padding: 40px;
            border-radius: 10px;
            margin-bottom: 30px;
            box-shadow: 0 5px 15px rgba(0,0,0,0.05);
        }}
        
        .section-title {{
            font-size: 2rem;
            margin-bottom: 20px;
            color: #2c3e50;
            border-bottom: 2px solid #3498db;
            padding-bottom: 10px;
        }}
        
        .services-grid {{
            display: grid;
            grid-template-columns: repeat(auto-fill, minmax(300px, 1fr));
            gap: 20px;
            margin-top: 20px;
        }}
        
        .service-card {{
            background: #f8f9fa;
            padding: 20px;
            border-radius: 8px;
            border-left: 4px solid #3498db;
        }}
        
        .service-card h3 {{
            color: #2c3e50;
            margin-bottom: 10px;
        }}
        
        .testimonials {{
            display: grid;
            grid-template-columns: repeat(auto-fill, minmax(350px, 1fr));
            gap: 20px;
            margin-top: 20px;
        }}
        
        .testimonial {{
            background: #e8f4f8;
            padding: 20px;
            border-radius: 8px;
            border-left: 4px solid #27ae60;
        }}
        
        .testimonial .rating {{
            color: #f39c12;
            margin-bottom: 10px;
            font-size: 1.2rem;
        }}
        
        .contact-info {{
            background: linear-gradient(135deg, #3498db 0%, #2980b9 100%);
            color: white;
            padding: 40px;
            border-radius: 10px;
            text-align: center;
            margin-top: 30px;
        }}
        
        .contact-info h2 {{
            margin-bottom: 20px;
        }}
        
        .contact-details {{
            font-size: 1.1rem;
            margin: 20px 0;
        }}
        
        .cta-button {{
            display: inline-block;
            background: #e74c3c;
            color: white;
            padding: 15px 30px;
            text-decoration: none;
            border-radius: 5px;
            font-size: 1.1rem;
            font-weight: bold;
            margin-top: 15px;
            transition: background 0.3s;
        }}
        
        .cta-button:hover {{
            background: #c0392b;
        }}
        
        footer {{
            text-align: center;
            padding: 20px;
            margin-top: 40px;
            color: #7f8c8d;
            font-size: 0.9rem;
        }}
        
        .disclaimer {{
            background: #fff3cd;
            border: 1px solid #ffeaa7;
            padding: 15px;
            border-radius: 5px;
            margin: 20px 0;
            text-align: center;
            color: #856404;
        }}
    </style>
</head>
<body>
    <header>
        <div class="container">
            <div class="hero">
                <h1>{headline}</h1>
                <p>Providing professional {business_type} services in the {city}, {state} area</p>
                
                <div class="stats">
                    <div class="stat">
                        <span class="number">{review_count}+</span>
                        <span class="label">Reviews</span>
                    </div>
                    <div class="stat">
                        <span class="number">{avg_rating}/5</span>
                        <span class="label">Rating</span>
                    </div>
                    <div class="stat">
                        <span class="number">{random.randint(5, 20)}+</span>
                        <span class="label">Years Experience</span>
                    </div>
                </div>
            </div>
        </div>
    </header>
    
    <div class="container">
        <div class="disclaimer">
            <strong>Website Preview</strong> - This site was created as a demonstration of what {business_name} could look like online. 
            The business owner can claim this site and customize it further.
        </div>
        
        <div class="content-section">
            <h2 class="section-title">About {business_name}</h2>
            <p>Welcome to {business_name}, your trusted partner for professional {business_type} services in {city}, {state}. 
            With over {random.randint(5, 20)} years of experience, we pride ourselves on delivering exceptional service 
            and building lasting relationships with our valued customers.</p>
            
            <p>Our team of skilled professionals is dedicated to providing high-quality workmanship and outstanding customer service. 
            We understand that every project is unique, and we work closely with each client to ensure their specific needs are met.</p>
        </div>
        
        <div class="content-section">
            <h2 class="section-title">Our Services</h2>
            <div class="services-grid">
                {''.join([f'<div class="service-card"><h3>{service}</h3><p>Professional {business_type} service with attention to detail and quality craftsmanship.</p></div>' for service in services[:4]])}
            </div>
        </div>
        
        <div class="content-section">
            <h2 class="section-title">What Our Customers Say</h2>
            <div class="testimonials">
                {''.join([f'<div class="testimonial"><div class="rating">★★★★★</div><p>"{testimonial}"</p></div>' for testimonial in testimonials[:3]])}
            </div>
        </div>
        
        <div class="contact-info">
            <h2>Contact Us Today</h2>
            <div class="contact-details">
                <p><strong>Phone:</strong> {lead['phone']}</p>
                <p><strong>Service Area:</strong> {city}, {state} and surrounding areas</p>
                <p><strong>Hours:</strong> {lead['hours']}</p>
            </div>
            <a href="tel:{lead['phone'].replace('(', '').replace(')', '').replace('-', '').replace(' ', '')}" class="cta-button">
                Call Now to Schedule Service
            </a>
        </div>
    </div>
    
    <footer>
        <p>© {datetime.now().year} {business_name}. All rights reserved.</p>
        <p>This is a website preview created for demonstration purposes.</p>
    </footer>
    
    <script>
        // Add QR code scanning functionality
        document.addEventListener('DOMContentLoaded', function() {{
            // Simulate QR code tracking if needed
            console.log('Website loaded for {business_name}');
        }});
    </script>
</body>
</html>"""
    
    # Create directory for this business
    business_dir = Path(f"websites/{lead['id']}")
    business_dir.mkdir(parents=True, exist_ok=True)
    
    # Write the HTML file
    with open(business_dir / "index.html", 'w', encoding='utf-8') as f:
        f.write(html_content)
    
    # Create a simple QR code placeholder (in a real system, this would generate an actual QR code)
    qr_content = f"""
<!-- QR Code Placeholder for {business_name} -->
<div style="position: fixed; bottom: 20px; right: 20px; background: white; padding: 10px; border: 2px solid #333; border-radius: 5px;">
    <div style="font-weight: bold; margin-bottom: 5px;">Scan for Full Preview</div>
    <div style="font-family: monospace; font-size: 8px; letter-spacing: 1px;">
        █▀▀▀▀▀█ █▀▄▀█ █▀▀▀▀▀█ █▀▀▀▀▀█ █▀▀▀▀▀█ 
        █ ███ █ █ ▀ █ █ ███ █ █  ▀ █ █  ▀ █ 
        █ ▀▀▀ █ █ ▀ █ █ ▀▀▀ █ █ ███ █ █ ███ █ 
        ▀▀▀▀▀▀▀ ▀▀▀▀▀ ▀▀▀▀▀▀▀ ▀▀▀▀▀▀▀ ▀▀▀▀▀▀▀ 
        █▀▀▀▀▀█ █  ▀ █ █▀█ ▀██▀ █▀▀▀▀▀█ █▀▀▀▀▀█
    </div>
    <div>ID: {lead['id']}</div>
</div>
"""
    
    # Append QR code to the HTML
    with open(business_dir / "index.html", 'a', encoding='utf-8') as f:
        f.write(qr_content)
    
    # Create a simple info file with business details
    info = {
        'business_id': lead['id'],
        'business_name': lead['business_name'],
        'category': lead['category'],
        'location': f"{lead['city']}, {lead['state']}",
        'generated_at': datetime.now().isoformat(),
        'preview_url': f"websites/{lead['id']}/index.html",
        'qr_code_id': f"qr_{lead['id']}",
        'qualification_score': lead['qualification_score']
    }
    
    with open(business_dir / "info.json", 'w') as f:
        json.dump(info, f, indent=2)
    
    return info

def generate_websites_for_leads(leads, count=10):
    """Generate websites for the top qualified leads."""
    print(f"🎨 Generating websites for top {count} leads...")
    
    # Get top leads
    top_leads = sorted(leads, key=lambda x: x['qualification_score'], reverse=True)[:count]
    
    generated_sites = []
    for i, lead in enumerate(top_leads):
        print(f"   Generating website {i+1}/{len(top_leads)}: {lead['business_name']}")
        site_info = generate_website_for_lead(lead)
        generated_sites.append(site_info)
    
    print(f"✅ Generated {len(generated_sites)} websites")
    return generated_sites

def main():
    print("🌐 Starting website generation module...")
    
    # Load qualified leads from CSV
    import csv
    leads = []
    
    try:
        with open('leads/qualified_leads.csv', 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            leads = [dict(row) for row in reader]
        
        print(f"📋 Loaded {len(leads)} qualified leads from CSV")
        
        # Generate websites for top 10 leads
        generated_sites = generate_websites_for_leads(leads, 10)
        
        # Create summary file
        summary = {
            'generated_at': datetime.now().isoformat(),
            'sites_created': len(generated_sites),
            'top_businesses': [site['business_name'] for site in generated_sites],
            'total_potential_sites': len(leads)
        }
        
        with open('reports/website_generation_summary.json', 'w') as f:
            json.dump(summary, f, indent=2)
        
        print(f"\n📈 Website Generation Summary:")
        print(f"   Sites Created: {len(generated_sites)}")
        print(f"   Top Businesses: {', '.join([s['business_name'] for s in generated_sites[:3]])}...")
        print(f"   Files Created: reports/website_generation_summary.json")
        
        print(f"\n📁 Website directories created:")
        for site in generated_sites[:5]:  # Show first 5
            print(f"   - websites/{site['business_id']}/")
        
        if len(generated_sites) > 5:
            print(f"   ... and {len(generated_sites)-5} more")
        
        return generated_sites
        
    except FileNotFoundError:
        print("❌ Error: qualified_leads.csv not found")
        print("💡 Run discover_leads.py first to generate leads")
        return []

if __name__ == '__main__':
    main()