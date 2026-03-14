#!/usr/bin/env python3
"""
Autonomous Growth Agent - Postcard Creation Module

Generates print-ready postcards for each qualified business.
"""

import json
import os
from pathlib import Path
from datetime import datetime

# Load configuration
with open('config.json', 'r') as f:
    config = json.load(f)

def generate_postcard_content(lead, website_info):
    """Generate postcard content for a lead business."""
    
    # Create personalized postcard content
    business_name = lead['business_name']
    category = lead['category']
    city = lead['city']
    state = lead['state']
    phone = lead['phone']
    
    # Front side content
    front_headlines = [
        f"We built your business a website preview!",
        f"Your {category} business now has a website!",
        f"See how {business_name} could look online!",
        f"A website preview created just for you!",
        f"Discover your online business potential!"
    ]
    
    front_message = f"""
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{business_name} Postcard Front</title>
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Montserrat:wght@400;600;700&family=Open+Sans:wght@400;600&display=swap');
        
        body {{
            margin: 0;
            padding: 0;
            font-family: 'Open Sans', Arial, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            height: 400px; /* Postcard height */
            width: 600px; /* Postcard width */
            display: flex;
            align-items: center;
            justify-content: center;
            color: white;
            position: relative;
            overflow: hidden;
        }}
        
        .postcard-front {{
            text-align: center;
            padding: 30px;
            width: 100%;
            height: 100%;
            display: flex;
            flex-direction: column;
            justify-content: center;
            align-items: center;
            position: relative;
            z-index: 2;
        }}
        
        .logo {{
            font-size: 24px;
            font-weight: bold;
            margin-bottom: 20px;
            color: #FFD700;
            text-shadow: 0 2px 4px rgba(0,0,0,0.3);
        }}
        
        .headline {{
            font-size: 28px;
            font-weight: bold;
            margin-bottom: 15px;
            font-family: 'Montserrat', sans-serif;
            text-shadow: 0 2px 4px rgba(0,0,0,0.3);
        }}
        
        .business-name {{
            font-size: 32px;
            font-weight: bold;
            margin: 10px 0;
            color: #FFD700;
            font-family: 'Montserrat', sans-serif;
            text-shadow: 0 2px 4px rgba(0,0,0,0.3);
        }}
        
        .sub-headline {{
            font-size: 18px;
            margin-bottom: 25px;
            opacity: 0.9;
        }}
        
        .qr-placeholder {{
            width: 120px;
            height: 120px;
            background: white;
            border-radius: 10px;
            display: flex;
            align-items: center;
            justify-content: center;
            margin: 20px auto;
            box-shadow: 0 4px 8px rgba(0,0,0,0.3);
        }}
        
        .qr-code {{
            font-family: 'Courier New', monospace;
            font-size: 8px;
            line-height: 8px;
            color: #333;
            text-align: center;
        }}
        
        .scan-text {{
            font-size: 14px;
            font-weight: 600;
            margin-top: 10px;
            color: #FFD700;
        }}
        
        .watermark {{
            position: absolute;
            bottom: 10px;
            right: 10px;
            font-size: 10px;
            opacity: 0.6;
        }}
        
        .decoration {{
            position: absolute;
            top: 0;
            left: 0;
            width: 100%;
            height: 100%;
            background: radial-gradient(circle at 10% 20%, rgba(255,255,255,0.1) 0%, transparent 20%),
                        radial-gradient(circle at 90% 80%, rgba(255,255,255,0.1) 0%, transparent 20%);
            z-index: 1;
        }}
    </style>
</head>
<body>
    <div class="decoration"></div>
    <div class="postcard-front">
        <div class="logo">WEB PREVIEW SERVICES</div>
        <div class="headline">{random.choice(front_headlines)}</div>
        <div class="business-name">{business_name}</div>
        <div class="sub-headline">Scan to see your custom website preview</div>
        
        <div class="qr-placeholder">
            <div class="qr-code">
                █▀▀▀▀▀█<br>
                █ ███ █<br>
                █ ▀▀▀ █<br>
                ▀▀▀▀▀▀▀<br>
                ID:{lead['id'][-4:]}
            </div>
        </div>
        <div class="scan-text">SCAN TO VIEW</div>
        
        <div class="watermark">Preview #{lead['id'][-6:]}</div>
    </div>
</body>
</html>
"""
    
    # Back side content
    back_message = f"""
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{business_name} Postcard Back</title>
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Montserrat:wght@400;600;700&family=Open+Sans:wght@400;600&display=swap');
        
        body {{
            margin: 0;
            padding: 0;
            font-family: 'Open Sans', Arial, sans-serif;
            background: linear-gradient(135deg, #f8f9fa 0%, #e9ecef 100%);
            height: 400px; /* Postcard height */
            width: 600px; /* Postcard width */
            display: flex;
            align-items: center;
            justify-content: center;
            color: #333;
            position: relative;
        }}
        
        .postcard-back {{
            padding: 30px;
            width: 100%;
            height: 100%;
            display: flex;
            flex-direction: column;
        }}
        
        .personalized-greeting {{
            font-size: 20px;
            font-weight: bold;
            margin-bottom: 15px;
            color: #2c3e50;
            font-family: 'Montserrat', sans-serif;
        }}
        
        .main-message {{
            font-size: 16px;
            line-height: 1.6;
            margin-bottom: 20px;
            flex-grow: 1;
        }}
        
        .benefits {{
            background: #e3f2fd;
            padding: 15px;
            border-radius: 8px;
            margin: 10px 0;
        }}
        
        .benefits h3 {{
            font-size: 14px;
            margin-bottom: 8px;
            color: #1976d2;
        }}
        
        .benefits ul {{
            margin-left: 15px;
            font-size: 13px;
        }}
        
        .contact-box {{
            background: #4caf50;
            color: white;
            padding: 15px;
            border-radius: 8px;
            text-align: center;
            margin-top: 10px;
        }}
        
        .contact-box h3 {{
            font-size: 18px;
            margin-bottom: 5px;
        }}
        
        .contact-box p {{
            font-size: 14px;
            margin: 2px 0;
        }}
        
        .company-info {{
            font-size: 12px;
            text-align: center;
            margin-top: 10px;
            color: #6c757d;
        }}
        
        .qr-direction {{
            text-align: center;
            font-weight: bold;
            color: #1976d2;
            margin: 10px 0;
        }}
    </style>
</head>
<body>
    <div class="postcard-back">
        <div class="personalized-greeting">Hello from {city}, {state}!</div>
        
        <div class="main-message">
            <p>We noticed that <strong>{business_name}</strong> doesn't have a strong online presence, and we wanted to help. We've created a custom website preview that showcases how your business could look online.</p>
            
            <div class="qr-direction">📱 SCAN THE QR CODE ON THE FRONT TO SEE YOUR WEBSITE PREVIEW</div>
            
            <p>In today's digital world, having an online presence is crucial for attracting new customers and growing your business. Our preview demonstrates:</p>
        </div>
        
        <div class="benefits">
            <h3>Benefits of Online Presence:</h3>
            <ul>
                <li>Reach new customers actively searching for your services</li>
                <li>Showcase your work and customer testimonials</li>
                <li>Provide easy contact and booking options</li>
                <li>Compete effectively with other local businesses</li>
            </ul>
        </div>
        
        <div class="contact-box">
            <h3>Ready to Claim Your Site?</h3>
            <p>Visit your preview and request to customize it for your business</p>
            <p>Call: {phone}</p>
        </div>
        
        <div class="company-info">
            Web Preview Services • Helping Local Businesses Grow Online<br>
            Licensed and insured • Serving {city}, {state} area
        </div>
    </div>
</body>
</html>
"""
    
    # Create directory for this business's postcard
    postcard_dir = Path(f"postcards/{lead['id']}")
    postcard_dir.mkdir(parents=True, exist_ok=True)
    
    # Write front and back HTML files
    with open(postcard_dir / "front.html", 'w', encoding='utf-8') as f:
        f.write(front_message)
    
    with open(postcard_dir / "back.html", 'w', encoding='utf-8') as f:
        f.write(back_message)
    
    # Create a combined preview
    combined_preview = f"""
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{business_name} Postcard Preview</title>
    <style>
        body {{
            margin: 20px;
            font-family: Arial, sans-serif;
            background: #f0f0f0;
        }}
        .postcard-container {{
            display: flex;
            gap: 20px;
            justify-content: center;
            margin-top: 20px;
        }}
        .postcard-preview {{
            border: 1px solid #ddd;
            border-radius: 10px;
            overflow: hidden;
            box-shadow: 0 4px 8px rgba(0,0,0,0.1);
            background: white;
        }}
        .postcard-title {{
            text-align: center;
            margin-bottom: 10px;
            color: #333;
        }}
        iframe {{
            width: 600px;
            height: 400px;
            border: none;
        }}
    </style>
</head>
<body>
    <h1>Postcard Preview for {business_name}</h1>
    <div class="postcard-container">
        <div>
            <div class="postcard-title">Front Side</div>
            <div class="postcard-preview">
                <iframe src="front.html"></iframe>
            </div>
        </div>
        <div>
            <div class="postcard-title">Back Side</div>
            <div class="postcard-preview">
                <iframe src="back.html"></iframe>
            </div>
        </div>
    </div>
</body>
</html>
"""
    
    with open(postcard_dir / "preview.html", 'w', encoding='utf-8') as f:
        f.write(combined_preview)
    
    # Create info file
    info = {
        'business_id': lead['id'],
        'business_name': business_name,
        'category': category,
        'postcard_files': {
            'front_html': f"postcards/{lead['id']}/front.html",
            'back_html': f"postcards/{lead['id']}/back.html",
            'preview_html': f"postcards/{lead['id']}/preview.html"
        },
        'generated_at': datetime.now().isoformat(),
        'website_preview_url': website_info['preview_url'] if website_info else None,
        'tracking_id': f"pc_{lead['id']}",
        'mail_ready': True
    }
    
    with open(postcard_dir / "info.json", 'w') as f:
        json.dump(info, f, indent=2)
    
    return info

def generate_postcards_for_businesses(websites_data):
    """Generate postcards for businesses that have websites."""
    import random
    global random  # Re-import random to use in the function
    
    print(f"📮 Generating postcards for {len(websites_data)} businesses...")
    
    generated_postcards = []
    for i, website_info in enumerate(websites_data):
        # Load the corresponding lead data
        import csv
        leads = []
        with open('leads/qualified_leads.csv', 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            leads = [dict(row) for row in reader]
        
        # Find the matching lead
        matching_lead = None
        for lead in leads:
            if lead['id'] == website_info['business_id']:
                matching_lead = lead
                break
        
        if matching_lead:
            print(f"   Generating postcard {i+1}/{len(websites_data)}: {matching_lead['business_name']}")
            postcard_info = generate_postcard_content(matching_lead, website_info)
            generated_postcards.append(postcard_info)
        else:
            print(f"   Warning: No matching lead found for {website_info['business_id']}")
    
    print(f"✅ Generated {len(generated_postcards)} postcards")
    return generated_postcards

def main():
    print("📮 Starting postcard creation module...")
    
    # Load website data from the websites directory
    websites_data = []
    websites_dir = Path("websites")
    
    if not websites_dir.exists():
        print("❌ Error: websites directory not found")
        print("💡 Run generate_websites.py first to create websites")
        return []
    
    # Look for info.json files in each business website directory
    for business_dir in websites_dir.iterdir():
        if business_dir.is_dir():
            info_file = business_dir / "info.json"
            if info_file.exists():
                with open(info_file, 'r') as f:
                    info = json.load(f)
                    websites_data.append(info)
    
    print(f"📋 Loaded {len(websites_data)} websites to create postcards for")
    
    if not websites_data:
        print("💡 No websites found - run generate_websites.py first")
        return []
    
    # Generate postcards for all websites
    generated_postcards = generate_postcards_for_businesses(websites_data[:10])  # Limit to first 10
    
    # Create summary file
    summary = {
        'generated_at': datetime.now().isoformat(),
        'postcards_created': len(generated_postcards),
        'sample_businesses': [pc['business_name'] for pc in generated_postcards[:3]],
        'total_possible': len(websites_data)
    }
    
    Path('reports').mkdir(exist_ok=True)
    with open('reports/postcard_generation_summary.json', 'w') as f:
        json.dump(summary, f, indent=2)
    
    print(f"\n📈 Postcard Generation Summary:")
    print(f"   Postcards Created: {len(generated_postcards)}")
    print(f"   Sample Businesses: {', '.join(summary['sample_businesses'])}")
    print(f"   Files Created: reports/postcard_generation_summary.json")
    
    print(f"\n📁 Postcard directories created:")
    for pc in generated_postcards[:5]:  # Show first 5
        print(f"   - postcards/{pc['business_id']}/")
    
    if len(generated_postcards) > 5:
        print(f"   ... and {len(generated_postcards)-5} more")
    
    return generated_postcards

if __name__ == '__main__':
    main()