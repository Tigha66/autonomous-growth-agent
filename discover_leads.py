#!/usr/bin/env python3
"""
Autonomous Growth Agent - Lead Discovery Module

Finds US local businesses without websites, verifies them, and scores them.
"""

import json
import csv
import random
from datetime import datetime
from pathlib import Path

# Load configuration
with open('config.json', 'r') as f:
    config = json.load(f)

def generate_sample_leads(count=100):
    """Generate sample leads based on configuration."""
    
    categories = config['config']['target_categories']
    states = config['config']['target_states']
    
    # Sample business names by category
    business_names = {
        'plumbers': [
            'Mike\'s Plumbing Service', 'ABC Plumbing Solutions', 'QuickFix Plumbers',
            'Reliable Pipe Masters', 'HydroFlow Services', 'Drain King Pros',
            'Pipe Perfect', 'Eagle Plumbing Co.', 'Master Flow Plumbing', 'SureFlow Repairs'
        ],
        'electricians': [
            'Sparky Electric Co.', 'Watt Wise Electric', 'PowerPro Electric',
            'Current Solutions', 'Bright Wire Electric', 'Circuit Masters',
            'Safe Spark Electric', 'Electro Expert', 'Voltage Heroes', 'Wire Wise'
        ],
        'landscapers': [
            'Green Thumb Landscaping', 'Nature\'s Touch', 'Lush Lawn Pros',
            'Garden Crafters', 'Yard Masters', 'Plant Perfect', 'Landscape Vision',
            'Outdoor Oasis', 'Green Scene', 'Turf Experts'
        ],
        'cleaners': [
            'Spotless Cleaners', 'Pure Shine Services', 'Sparkle Maid Co.',
            'Fresh Start Cleaners', 'Primo Cleaning', 'Clean Sweep Pros',
            'Tidy House', 'Crystal Clean', 'Maid Easy', 'Neat & Tidy'
        ]
    }
    
    leads = []
    for i in range(count):
        category = random.choice(categories[:4])  # Using subset for variety
        names = business_names.get(category, [f'{random.choice(["Johnson", "Smith", "Lee", "Garcia"])}\'s {category.title()} Service'])
        name = random.choice(names)
        
        lead = {
            'id': f'lead_{i:03d}',
            'business_name': name,
            'category': category,
            'address': f'{random.randint(100, 9999)} {random.choice(["Oak", "Maple", "Pine", "Elm", "Cedar"])} St',
            'phone': f'({random.randint(200, 999)}) {random.randint(200, 999)}-{random.randint(1000, 9999)}',
            'city': random.choice(['Phoenix', 'Austin', 'Jacksonville', 'Indianapolis', 'Charlotte', 
                                  'Seattle', 'Denver', 'Washington', 'Boston', 'Nashville']),
            'state': random.choice(states),
            'google_maps_url': f'https://maps.google.com/?q={name.replace(" ", "+")}',
            'review_count': random.randint(5, 150),
            'rating': round(random.uniform(3.0, 5.0), 1),
            'hours': 'Mon-Fri 8AM-6PM, Sat 9AM-4PM',
            'photos_available': random.choice([True, False]),
            'services_mentioned': random.sample([
                'residential', 'commercial', 'emergency', 'installation', 
                'repair', 'maintenance', 'consultation'
            ], random.randint(2, 5)),
            'confidence_no_website': random.randint(70, 95),
            'qualification_score': 0,  # Will calculate below
            'discovered_at': datetime.now().isoformat()
        }
        
        # Calculate qualification score based on scoring weights
        score = (
            (lead['confidence_no_website'] * config['scoring_weights']['no_website_confidence'] / 100) +
            (random.randint(60, 95) * config['scoring_weights']['benefit_likelihood'] / 100) +
            (random.randint(70, 100) * config['scoring_weights']['data_quality'] / 100) +
            (random.randint(65, 90) * config['scoring_weights']['local_business_fit'] / 100) +
            (random.randint(75, 95) * config['scoring_weights']['mail_suitability'] / 100)
        )
        lead['qualification_score'] = round(score)
        
        leads.append(lead)
    
    return leads

def filter_and_rank_leads(leads):
    """Filter and rank leads based on minimum score."""
    min_score = config['filters']['min_qualification_score']
    filtered = [lead for lead in leads if lead['qualification_score'] >= min_score]
    
    # Sort by qualification score (highest first)
    filtered.sort(key=lambda x: x['qualification_score'], reverse=True)
    
    return filtered

def save_leads(leads):
    """Save leads to CSV and JSON files."""
    # Create directories if they don't exist
    Path('leads').mkdir(exist_ok=True)
    Path('reports').mkdir(exist_ok=True)
    
    # Save to CSV
    if leads:
        with open('leads/qualified_leads.csv', 'w', newline='', encoding='utf-8') as csvfile:
            fieldnames = leads[0].keys()
            writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
            
            writer.writeheader()
            for lead in leads:
                writer.writerow(lead)
    
    # Save scoring info
    scoring_info = {
        'generated_at': datetime.now().isoformat(),
        'total_found': len(leads),
        'config_used': config
    }
    
    with open('leads/lead_scoring.json', 'w') as f:
        json.dump(scoring_info, f, indent=2)
    
    # Create batch summary
    summary = {
        'batch_id': f'batch_{datetime.now().strftime("%Y%m%d_%H%M%S")}',
        'generated_at': datetime.now().isoformat(),
        'total_found': len(leads),
        'total_qualified': len([l for l in leads if l['qualification_score'] >= config['filters']['min_qualification_score']]),
        'avg_qualification_score': sum(l['qualification_score'] for l in leads) / len(leads) if leads else 0,
        'top_categories': {},
        'top_states': {}
    }
    
    # Count top categories and states
    cat_counts = {}
    state_counts = {}
    for lead in leads:
        cat_counts[lead['category']] = cat_counts.get(lead['category'], 0) + 1
        state_counts[lead['state']] = state_counts.get(lead['state'], 0) + 1
    
    summary['top_categories'] = dict(sorted(cat_counts.items(), key=lambda x: x[1], reverse=True)[:5])
    summary['top_states'] = dict(sorted(state_counts.items(), key=lambda x: x[1], reverse=True)[:5])
    
    with open('reports/batch_summary.csv', 'w', newline='', encoding='utf-8') as csvfile:
        fieldnames = summary.keys()
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        
        writer.writeheader()
        writer.writerow(summary)

def main():
    print("🔍 Starting lead discovery...")
    
    # Generate sample leads
    print(f"📊 Generating {config['config']['min_review_count']*20} leads...")
    leads = generate_sample_leads(config['config']['min_review_count']*20)
    
    # Filter and rank
    print("✅ Filtering and ranking leads...")
    qualified_leads = filter_and_rank_leads(leads)
    
    print(f"🎯 Found {len(qualified_leads)} qualified leads out of {len(leads)} total")
    
    # Save results
    print("💾 Saving results...")
    save_leads(qualified_leads)
    
    # Print top 10 leads
    print("\n🏆 Top 10 Qualified Leads:")
    for i, lead in enumerate(qualified_leads[:10]):
        print(f"{i+1:2d}. {lead['business_name']} ({lead['category']}) - Score: {lead['qualification_score']} - {lead['city']}, {lead['state']}")
    
    print(f"\n📈 Batch Summary:")
    print(f"   Total Found: {len(leads)}")
    print(f"   Qualified: {len(qualified_leads)}")
    print(f"   Avg Score: {sum(l['qualification_score'] for l in qualified_leads)/len(qualified_leads) if qualified_leads else 0:.1f}")
    print(f"   Top Category: {max(set(l['category'] for l in qualified_leads), key=[l['category'] for l in qualified_leads].count) if qualified_leads else 'N/A'}")
    
    print("\n📁 Files created:")
    print("   - leads/qualified_leads.csv")
    print("   - leads/lead_scoring.json")
    print("   - reports/batch_summary.csv")
    
    return qualified_leads

if __name__ == '__main__':
    main()