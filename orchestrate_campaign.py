#!/usr/bin/env python3
"""
Autonomous Growth Agent - Main Orchestrator

End-to-end pipeline for finding businesses, creating websites, and preparing postcards.
"""

import subprocess
import json
import os
from pathlib import Path
from datetime import datetime
import csv

def run_discovery():
    """Run the lead discovery module."""
    print("🔍 Running lead discovery...")
    result = subprocess.run(['python3', 'discover_leads.py'], capture_output=True, text=True, cwd='/data/.openclaw/workspace/growth-agent')
    if result.returncode == 0:
        print("✅ Lead discovery completed")
        return True
    else:
        print(f"❌ Lead discovery failed: {result.stderr}")
        return False

def run_website_generation():
    """Run the website generation module."""
    print("🌐 Running website generation...")
    result = subprocess.run(['python3', 'generate_websites.py'], capture_output=True, text=True, cwd='/data/.openclaw/workspace/growth-agent')
    if result.returncode == 0:
        print("✅ Website generation completed")
        return True
    else:
        print(f"❌ Website generation failed: {result.stderr}")
        return False

def run_postcard_generation():
    """Run the postcard generation module."""
    print("📮 Running postcard generation...")
    result = subprocess.run(['python3', 'generate_postcards.py'], capture_output=True, text=True, cwd='/data/.openclaw/workspace/growth-agent')
    if result.returncode == 0:
        print("✅ Postcard generation completed")
        return True
    else:
        print(f"❌ Postcard generation failed: {result.stderr}")
        return False

def create_campaign_dashboard():
    """Create the campaign dashboard with all collected metrics."""
    print("📊 Creating campaign dashboard...")
    
    # Collect data from all modules
    dashboard_data = {
        'campaign_id': f"campaign_{datetime.now().strftime('%Y%m%d_%H%M%S')}",
        'started_at': datetime.now().isoformat(),
        'modules_executed': [],
        'metrics': {
            'total_found': 0,
            'total_qualified': 0,
            'websites_generated': 0,
            'postcards_prepared': 0,
            'mailing_records': 0,
            'estimated_cost': 0,
            'roi_projection': 0
        },
        'breakdown': {
            'by_category': {},
            'by_location': {},
            'by_score': {}
        },
        'files_created': [],
        'next_actions': []
    }
    
    # Load lead discovery results
    try:
        with open('reports/batch_summary.csv', 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            rows = list(reader)
            if rows:
                row = rows[0]  # Get first (and usually only) row
                dashboard_data['metrics']['total_found'] = int(row.get('total_found', 0))
                dashboard_data['metrics']['total_qualified'] = int(row.get('total_qualified', 0))
                dashboard_data['modules_executed'].append('lead_discovery')
                dashboard_data['files_created'].extend([
                    'leads/qualified_leads.csv',
                    'leads/lead_scoring.json',
                    'reports/batch_summary.csv'
                ])
    except FileNotFoundError:
        print("⚠️ Lead discovery results not found")
    
    # Load website generation results
    try:
        with open('reports/website_generation_summary.json', 'r') as f:
            website_data = json.load(f)
            dashboard_data['metrics']['websites_generated'] = website_data.get('sites_created', 0)
            dashboard_data['modules_executed'].append('website_generation')
            dashboard_data['files_created'].append('reports/website_generation_summary.json')
    except FileNotFoundError:
        print("⚠️ Website generation results not found")
    
    # Load postcard generation results
    try:
        with open('reports/postcard_generation_summary.json', 'r') as f:
            postcard_data = json.load(f)
            dashboard_data['metrics']['postcards_prepared'] = postcard_data.get('postcards_created', 0)
            dashboard_data['modules_executed'].append('postcard_generation')
            dashboard_data['files_created'].append('reports/postcard_generation_summary.json')
    except FileNotFoundError:
        print("⚠️ Postcard generation results not found")
    
    # Create breakdown by category (from qualified leads)
    try:
        categories = {}
        with open('leads/qualified_leads.csv', 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for row in reader:
                cat = row.get('category', 'Unknown')
                categories[cat] = categories.get(cat, 0) + 1
        
        dashboard_data['breakdown']['by_category'] = dict(sorted(categories.items(), key=lambda x: x[1], reverse=True)[:10])
    except FileNotFoundError:
        print("⚠️ Cannot create category breakdown - leads file not found")
    
    # Add next actions based on what was executed
    if 'lead_discovery' not in dashboard_data['modules_executed']:
        dashboard_data['next_actions'].append('Run lead discovery (discover_leads.py)')
    
    if 'website_generation' not in dashboard_data['modules_executed']:
        dashboard_data['next_actions'].append('Run website generation (generate_websites.py)')
    
    if 'postcard_generation' not in dashboard_data['modules_executed']:
        dashboard_data['next_actions'].append('Run postcard generation (generate_postcards.py)')
    
    if not dashboard_data['next_actions']:
        dashboard_data['next_actions'].extend([
            'Prepare mailing data',
            'Schedule direct mail campaign',
            'Set up response tracking',
            'Monitor QR code scans',
            'Follow up with interested businesses'
        ])
    
    # Add estimated metrics
    if dashboard_data['metrics']['postcards_prepared'] > 0:
        # Estimate based on industry averages
        response_rate = 0.03  # 3% response rate
        conversion_rate = 0.15  # 15% of responders convert
        avg_project_value = 2500  # $2,500 average project
        
        responses = dashboard_data['metrics']['postcards_prepared'] * response_rate
        conversions = responses * conversion_rate
        revenue = conversions * avg_project_value
        
        dashboard_data['metrics']['estimated_responses'] = round(responses)
        dashboard_data['metrics']['estimated_conversions'] = round(conversions)
        dashboard_data['metrics']['estimated_revenue'] = round(revenue)
        dashboard_data['metrics']['roi_projection'] = round(revenue / (dashboard_data['metrics']['postcards_prepared'] * 2))  # Assuming $2/postcard cost
    
    # Create dashboard HTML
    html_content = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Autonomous Growth Agent - Campaign Dashboard</title>
    <style>
        * {{
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }}
        
        body {{
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: #333;
            line-height: 1.6;
            padding: 20px;
        }}
        
        .container {{
            max-width: 1200px;
            margin: 0 auto;
            background: white;
            border-radius: 15px;
            box-shadow: 0 10px 30px rgba(0,0,0,0.2);
            overflow: hidden;
        }}
        
        header {{
            background: linear-gradient(135deg, #2c3e50 0%, #34495e 100%);
            color: white;
            padding: 30px;
            text-align: center;
        }}
        
        h1 {{
            font-size: 2.5rem;
            margin-bottom: 10px;
        }}
        
        .subtitle {{
            font-size: 1.2rem;
            opacity: 0.9;
            margin-bottom: 20px;
        }}
        
        .campaign-id {{
            background: rgba(255,255,255,0.1);
            padding: 8px 15px;
            border-radius: 20px;
            display: inline-block;
            font-size: 0.9rem;
        }}
        
        .dashboard {{
            padding: 30px;
        }}
        
        .metrics-grid {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
            gap: 20px;
            margin-bottom: 30px;
        }}
        
        .metric-card {{
            background: linear-gradient(135deg, #74b9ff 0%, #0984e3 100%);
            color: white;
            padding: 25px;
            border-radius: 10px;
            text-align: center;
            box-shadow: 0 5px 15px rgba(0,0,0,0.1);
        }}
        
        .metric-number {{
            font-size: 2.5rem;
            font-weight: bold;
            margin-bottom: 10px;
        }}
        
        .metric-label {{
            font-size: 1rem;
            opacity: 0.9;
        }}
        
        .section {{
            margin-bottom: 40px;
            padding: 25px;
            background: #f8f9fa;
            border-radius: 10px;
        }}
        
        .section-title {{
            font-size: 1.5rem;
            margin-bottom: 20px;
            color: #2c3e50;
            border-bottom: 2px solid #3498db;
            padding-bottom: 10px;
        }}
        
        .breakdown-grid {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
            gap: 20px;
        }}
        
        .breakdown-card {{
            background: white;
            padding: 20px;
            border-radius: 8px;
            box-shadow: 0 3px 10px rgba(0,0,0,0.08);
        }}
        
        .breakdown-title {{
            font-weight: bold;
            margin-bottom: 15px;
            color: #2c3e50;
        }}
        
        .breakdown-item {{
            display: flex;
            justify-content: space-between;
            padding: 8px 0;
            border-bottom: 1px solid #eee;
        }}
        
        .breakdown-value {{
            font-weight: bold;
            color: #3498db;
        }}
        
        .files-list {{
            background: white;
            padding: 20px;
            border-radius: 8px;
            max-height: 300px;
            overflow-y: auto;
        }}
        
        .file-item {{
            padding: 8px 0;
            border-bottom: 1px solid #eee;
        }}
        
        .actions-list {{
            list-style: none;
            padding: 0;
        }}
        
        .action-item {{
            padding: 12px 15px;
            margin-bottom: 10px;
            background: #e8f4f8;
            border-left: 4px solid #3498db;
            border-radius: 0 5px 5px 0;
        }}
        
        .status-indicator {{
            display: inline-block;
            padding: 3px 8px;
            border-radius: 12px;
            font-size: 0.8rem;
            margin-left: 10px;
        }}
        
        .status-complete {{
            background: #27ae60;
            color: white;
        }}
        
        .status-pending {{
            background: #f39c12;
            color: white;
        }}
        
        footer {{
            text-align: center;
            padding: 20px;
            background: #2c3e50;
            color: white;
            margin-top: 30px;
        }}
        
        .refresh-note {{
            font-size: 0.9rem;
            opacity: 0.8;
            margin-top: 10px;
        }}
    </style>
</head>
<body>
    <div class="container">
        <header>
            <h1>Autonomous Growth Agent</h1>
            <div class="subtitle">Web Design + Direct Mail Outreach Campaign</div>
            <div class="campaign-id">Campaign ID: {dashboard_data['campaign_id']}</div>
        </header>
        
        <div class="dashboard">
            <div class="metrics-grid">
                <div class="metric-card">
                    <div class="metric-number">{dashboard_data['metrics']['total_found']}</div>
                    <div class="metric-label">Businesses Found</div>
                </div>
                <div class="metric-card">
                    <div class="metric-number">{dashboard_data['metrics']['total_qualified']}</div>
                    <div class="metric-label">Qualified Leads</div>
                </div>
                <div class="metric-card">
                    <div class="metric-number">{dashboard_data['metrics']['websites_generated']}</div>
                    <div class="metric-label">Websites Generated</div>
                </div>
                <div class="metric-card">
                    <div class="metric-number">{dashboard_data['metrics']['postcards_prepared']}</div>
                    <div class="metric-label">Postcards Prepared</div>
                </div>
            </div>
            
            <div class="section">
                <h2 class="section-title">Campaign Breakdown</h2>
                <div class="breakdown-grid">
                    <div class="breakdown-card">
                        <div class="breakdown-title">By Category</div>
                        {''.join([f'<div class="breakdown-item"><span>{cat}</span> <span class="breakdown-value">{count}</span></div>' for cat, count in list(dashboard_data['breakdown']['by_category'].items())[:10]])}
                    </div>
                    
                    <div class="breakdown-card">
                        <div class="breakdown-title">Campaign Status</div>
                        <div class="breakdown-item">
                            <span>Lead Discovery</span>
                            <span class="breakdown-value">{'✓' if 'lead_discovery' in dashboard_data['modules_executed'] else '○'}</span>
                        </div>
                        <div class="breakdown-item">
                            <span>Website Generation</span>
                            <span class="breakdown-value">{'✓' if 'website_generation' in dashboard_data['modules_executed'] else '○'}</span>
                        </div>
                        <div class="breakdown-item">
                            <span>Postcard Creation</span>
                            <span class="breakdown-value">{'✓' if 'postcard_generation' in dashboard_data['modules_executed'] else '○'}</span>
                        </div>
                    </div>
                </div>
            </div>
            
            <div class="section">
                <h2 class="section-title">Generated Files</h2>
                <div class="files-list">
                    {''.join([f'<div class="file-item">{file}</div>' for file in dashboard_data['files_created']])}
                </div>
            </div>
            
            <div class="section">
                <h2 class="section-title">Next Actions</h2>
                <ul class="actions-list">
                    {''.join([f'<li class="action-item">{action}</li>' for action in dashboard_data['next_actions']])}
                </ul>
            </div>
            
            <div class="section">
                <h2 class="section-title">Projected ROI</h2>
                <div class="breakdown-grid">
                    <div class="breakdown-card">
                        <div class="breakdown-title">Estimated Responses</div>
                        <div style="font-size: 2rem; font-weight: bold; text-align: center; color: #27ae60;">{dashboard_data['metrics'].get('estimated_responses', 0)}</div>
                    </div>
                    <div class="breakdown-card">
                        <div class="breakdown-title">Estimated Conversions</div>
                        <div style="font-size: 2rem; font-weight: bold; text-align: center; color: #27ae60;">{dashboard_data['metrics'].get('estimated_conversions', 0)}</div>
                    </div>
                    <div class="breakdown-card">
                        <div class="breakdown-title">Projected Revenue</div>
                        <div style="font-size: 2rem; font-weight: bold; text-align: center; color: #27ae60;">${format(dashboard_data['metrics'].get('estimated_revenue', 0), ',')}</div>
                    </div>
                </div>
            </div>
        </div>
        
        <footer>
            <div>Autonomous Growth Agent Campaign Dashboard</div>
            <div class="refresh-note">Generated at {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}</div>
        </footer>
    </div>
</body>
</html>"""
    
    # Write dashboard HTML
    Path('reports').mkdir(exist_ok=True)
    with open('reports/campaign_dashboard.html', 'w', encoding='utf-8') as f:
        f.write(html_content)
    
    # Write JSON version
    with open('reports/campaign_dashboard.json', 'w') as f:
        json.dump(dashboard_data, f, indent=2)
    
    dashboard_data['dashboard_url'] = 'reports/campaign_dashboard.html'
    
    return dashboard_data

def main():
    print("🤖 Starting Autonomous Growth Agent Pipeline...")
    print("="*60)
    
    # Execute the full pipeline
    results = {}
    
    # Step 1: Lead Discovery
    results['discovery'] = run_discovery()
    
    # Step 2: Website Generation (only if discovery was successful)
    if results['discovery']:
        results['websites'] = run_website_generation()
    else:
        print("⚠️ Skipping website generation due to discovery failure")
        results['websites'] = False
    
    # Step 3: Postcard Generation (only if websites were generated)
    if results['websites']:
        results['postcards'] = run_postcard_generation()
    else:
        print("⚠️ Skipping postcard generation due to website generation failure")
        results['postcards'] = False
    
    # Step 4: Create dashboard
    print("📊 Creating campaign dashboard...")
    dashboard_data = create_campaign_dashboard()
    
    print("="*60)
    print("🏁 Autonomous Growth Agent Pipeline Complete!")
    print("="*60)
    
    print(f"📈 Campaign Dashboard: {dashboard_data['dashboard_url']}")
    print(f"🆔 Campaign ID: {dashboard_data['campaign_id']}")
    
    print("\n📊 Summary:")
    print(f"   Businesses Found: {dashboard_data['metrics']['total_found']}")
    print(f"   Qualified Leads: {dashboard_data['metrics']['total_qualified']}")
    print(f"   Websites Generated: {dashboard_data['metrics']['websites_generated']}")
    print(f"   Postcards Prepared: {dashboard_data['metrics']['postcards_prepared']}")
    
    print(f"\n📁 Files Created:")
    for file in dashboard_data['files_created'][:10]:  # Show first 10
        print(f"   - {file}")
    
    if len(dashboard_data['files_created']) > 10:
        print(f"   ... and {len(dashboard_data['files_created']) - 10} more")
    
    print(f"\n🚀 Next Actions:")
    for action in dashboard_data['next_actions'][:5]:  # Show first 5
        print(f"   • {action}")
    
    if len(dashboard_data['next_actions']) > 5:
        print(f"   ... and {len(dashboard_data['next_actions']) - 5} more")
    
    print("\n🔗 Open the dashboard to view full campaign metrics:")
    print(f"   file:///data/.openclaw/workspace/growth-agent/reports/campaign_dashboard.html")
    
    return dashboard_data

if __name__ == '__main__':
    main()