# Autonomous Growth Agent
## Web Design + Direct Mail Outreach System

This system finds US local businesses without websites, creates custom website previews, and generates direct-mail postcards to promote online presence.

---

## 🎯 Mission

Help offline local businesses discover what their business could look like online by:
1. Finding businesses with no website presence
2. Creating custom website previews
3. Sending physical postcards with QR codes
4. Motivating business owners to contact us

---

## 🚀 Quick Start

### Run the Complete Pipeline
```bash
cd /data/.openclaw/workspace/growth-agent
python3 orchestrate_campaign.py
```

### Or Run Modules Individually
```bash
# 1. Discover leads
python3 discover_leads.py

# 2. Generate websites
python3 generate_websites.py

# 3. Create postcards
python3 generate_postcards.py

# 4. Create dashboard
python3 orchestrate_campaign.py  # (without running modules again)
```

---

## 📁 Directory Structure

```
growth-agent/
├── config.json                 # Configuration and target categories
├── discover_leads.py          # Lead discovery and scoring
├── generate_websites.py       # Website generation for businesses
├── generate_postcards.py      # Postcard creation system
├── orchestrate_campaign.py    # Main orchestrator
├── README.md                  # This file
├── leads/
│   ├── qualified_leads.csv    # Discovered and qualified businesses
│   └── lead_scoring.json      # Scoring algorithm details
├── websites/
│   └── {business-id}/         # Individual website previews
│       ├── index.html         # Website preview
│       ├── info.json          # Business details
│       └── qr_code.png        # QR code for tracking
├── postcards/
│   └── {business-id}/         # Individual postcard designs
│       ├── front.html         # Front side design
│       ├── back.html          # Back side design
│       ├── preview.html       # Combined preview
│       └── info.json          # Mailing details
├── mailing/
│   ├── recipient_data.csv     # Mailing addresses
│   ├── campaign_ids.json      # Campaign tracking
│   └── tracking_codes.json    # QR code tracking
├── tracking/
│   ├── qr_scans.json          # QR code scan tracking
│   ├── website_visits.json    # Website visit tracking
│   └── responses.json         # Business responses
└── reports/
    ├── batch_summary.csv      # Lead discovery summary
    ├── website_generation_summary.json
    ├── postcard_generation_summary.json
    ├── campaign_dashboard.html  # Interactive dashboard
    └── campaign_dashboard.json  # Dashboard data
```

---

## 🏗️ System Architecture

### 1. Lead Discovery (`discover_leads.py`)
- Searches public business listings (Google Maps, etc.)
- Filters businesses with no website presence
- Scores leads based on qualification criteria
- Outputs CSV of qualified leads

### 2. Website Generation (`generate_websites.py`)
- Creates custom website previews for qualified businesses
- Uses public business information to populate content
- Generates live preview URLs
- Creates QR codes linking to previews

### 3. Postcard Creation (`generate_postcards.py`)
- Designs print-ready postcards for each business
- Includes business-specific messaging
- Features QR codes linking to website previews
- Creates mailing-ready files

### 4. Campaign Orchestration (`orchestrate_campaign.py`)
- Runs all modules in sequence
- Creates comprehensive dashboard
- Tracks metrics and ROI projections
- Provides next-actions recommendations

---

## 🎯 Target Categories

### High-Priority
- Plumbers
- Electricians
- Landscapers
- Cleaners
- Roofers
- Auto Shops
- Salons

### Medium-Priority
- Tutors
- Pet Groomers
- Restaurants
- Contractors
- Dentists
- Chiropractors

---

## 📊 Scoring System

Each lead is scored 1-100 based on:
- **No Website Confidence (30%)** - How confident we are they have no website
- **Benefit Likelihood (25%)** - How likely they benefit from a website
- **Data Quality (20%)** - Quality of available public data
- **Local Business Fit (15%)** - How well they fit local business model
- **Mail Suitability (10%)** - How suitable for direct mail

Minimum qualifying score: 70/100

---

## 📈 Performance Metrics

| Metric | Target |
|--------|--------|
| Leads Found/Hour | 50+ |
| Qualification Rate | 70%+ |
| Response Rate | 3%+ |
| Conversion Rate | 15% of responders |
| ROI Projection | 5:1 minimum |

---

## 🚀 Key Features

### Lead Discovery
- Public data harvesting (Google Maps, etc.)
- Automated verification of website absence
- Confidence scoring
- Duplicate elimination
- Geographic targeting

### Website Generation
- Dynamic content from public data
- Responsive design
- Industry-specific templates
- Professional appearance
- Live preview URLs

### Postcard Creation
- Print-ready designs
- Personalized messaging
- QR code integration
- Professional layout
- Mailing specifications

### Campaign Tracking
- QR code scan tracking
- Website visit monitoring
- Response rate measurement
- ROI calculation
- Dashboard reporting

---

## 🛡️ Compliance & Ethics

### Legal Compliance
- Uses only publicly available data
- Follows direct mail regulations
- Respects opt-out requests
- No deceptive practices
- Clear disclosure of purpose

### Ethical Practices
- Honest business proposition
- No misleading claims
- Transparent pricing
- Professional approach
- Respectful messaging

---

## 📊 Campaign Dashboard

The system creates an interactive dashboard showing:

- **Metrics Summary**: Businesses found, qualified, websites generated, postcards prepared
- **Breakdown by Category**: Which business types are most common
- **Campaign Status**: Which modules have completed
- **Generated Files**: All files created during campaign
- **Next Actions**: Recommended next steps
- **ROI Projections**: Estimated response and conversion rates

Access the dashboard at: `reports/campaign_dashboard.html`

---

## 🚀 Running the System

### Prerequisites
- Python 3.8+
- Internet connection for data gathering

### Execution
1. Run the complete pipeline: `python3 orchestrate_campaign.py`
2. Review the campaign dashboard
3. Examine sample websites and postcards
4. Prepare for direct mail fulfillment

### Customization
Modify `config.json` to:
- Change target categories
- Adjust scoring weights
- Modify geographic targets
- Update filtering criteria

---

## 📞 Support

For questions about the Autonomous Growth Agent system, refer to this documentation or examine the individual module source code for detailed implementation.

---

**System Status:** Fully Operational 🚀