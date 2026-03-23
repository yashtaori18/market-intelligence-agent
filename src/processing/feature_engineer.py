# src/processing/feature_engineer.py

import pandas as pd

def add_features(df):
    """Add derived columns for EDA and clustering"""
    df = df.copy()

    # 1. Funding size bucket
    def bucket_amount(amount):
        if pd.isna(amount):       return 'Unknown'
        elif amount < 1_000_000:  return 'Pre-Seed (<$1M)'
        elif amount < 10_000_000: return 'Seed ($1M–$10M)'
        elif amount < 50_000_000: return 'Series A ($10M–$50M)'
        elif amount < 200_000_000:return 'Series B ($50M–$200M)'
        else:                     return 'Growth Stage (>$200M)'

    df['funding_bucket'] = df['amount_usd'].apply(bucket_amount)

    # 2. Region from city
    north = ['Delhi', 'Gurugram', 'Noida', 'Chandigarh', 'Jaipur', 'Lucknow']
    south = ['Bangalore', 'Bengaluru', 'Chennai', 'Hyderabad', 'Kochi', 'Coimbatore']
    west  = ['Mumbai', 'Pune', 'Ahmedabad', 'Surat', 'Indore']
    east  = ['Kolkata', 'Bhubaneswar', 'Patna', 'Guwahati']

    def get_region(city):
        if pd.isna(city): return 'Unknown'
        city = str(city).strip().title()
        if any(c in city for c in north): return 'North'
        if any(c in city for c in south): return 'South'
        if any(c in city for c in west):  return 'West'
        if any(c in city for c in east):  return 'East'
        return 'Other'

    df['region'] = df['city'].apply(get_region)

    # 3. Sector category (group similar sectors)
    sector_map = {
        'Fintech': ['Fintech', 'Finance', 'Banking', 'Insurance', 'Payments'],
        'Healthtech': ['Health', 'Medical', 'Pharma', 'Biotech', 'Wellness'],
        'Edtech': ['Education', 'Edtech', 'E-Learning', 'Skill'],
        'Ecommerce/D2C': ['Ecommerce', 'D2C', 'Retail', 'Fashion', 'Consumer'],
        'SaaS/Enterprise': ['Saas', 'Enterprise', 'B2B', 'Software', 'Cloud'],
        'Logistics': ['Logistics', 'Supply Chain', 'Delivery', 'Transport'],
        'Agritech': ['Agri', 'Agriculture', 'Farm'],
        'Deep Tech/AI': ['Ai', 'Deep Tech', 'Machine Learning', 'Robotics', 'Space']
    }

    def get_sector_category(sector):
        if pd.isna(sector): return 'Other'
        sector = str(sector).strip().title()
        for category, keywords in sector_map.items():
            if any(kw.lower() in sector.lower() for kw in keywords):
                return category
        return 'Other'

    df['sector_category'] = df['sector'].apply(get_sector_category)

    print(f"✅ Features added: funding_bucket, region, sector_category")
    print(f"   Region distribution:\n{df['region'].value_counts().to_string()}")
    print(f"\n   Sector categories:\n{df['sector_category'].value_counts().to_string()}")
    return df
