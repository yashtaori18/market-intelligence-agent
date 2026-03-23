# src/processing/cleaner.py

import pandas as pd

def clean_funding_2020(df):
    """Clean Dataset 1 — Kaggle Funding 2020-2025"""
    df = df.copy()

    # Standardize column names
    df = df.rename(columns={
        'Company'           : 'company_name',
        'Sector'            : 'sector',
        'Headquarters'      : 'city',
        'Amount'            : 'amount_usd',
        'Funding_Round_Type': 'stage',
        'Lead_Investors'    : 'investors'
    })

    # Add missing columns so both datasets have same shape
    df['sub_vertical'] = None
    df['date']         = None

    # Clean nulls
    df['sector']    = df['sector'].fillna('Unknown')
    df['city']      = df['city'].fillna('Unknown')
    df['stage']     = df['stage'].fillna('Unknown')
    df['investors'] = df['investors'].fillna('Unknown')

    # Normalize text — strip whitespace, title case
    df['company_name'] = df['company_name'].str.strip().str.title()
    df['sector']       = df['sector'].str.strip().str.title()
    df['city']         = df['city'].str.strip().str.title()
    df['stage']        = df['stage'].str.strip().str.title()

    # Clean amount — remove $, commas, convert to float
    df['amount_usd'] = (
        df['amount_usd']
        .astype(str)
        .str.replace(r'[$,]', '', regex=True)
        .str.strip()
    )
    df['amount_usd'] = pd.to_numeric(df['amount_usd'], errors='coerce')

    # Add source tag
    df['source'] = 'kaggle_2020_2025'

    print(f"✅ Dataset 1 cleaned: {df.shape[0]} rows")
    return df


def clean_funding_2024(df):
    """Clean Dataset 2 — Funding 2024"""
    df = df.copy()

    # Standardize column names
    df = df.rename(columns={
        'Startup'               : 'company_name',
        'Industry'              : 'sector',
        'SubVertical'           : 'sub_vertical',
        'City'                  : 'city',
        'Investors'             : 'investors',
        'InvestmentType'        : 'stage',
        'InvestmentAmount_USD'  : 'amount_usd',
        'Date'                  : 'date'
    })

    # Clean nulls
    df['sector']       = df['sector'].fillna('Unknown')
    df['city']         = df['city'].fillna('Unknown')
    df['stage']        = df['stage'].fillna('Unknown')
    df['investors']    = df['investors'].fillna('Unknown')
    df['sub_vertical'] = df['sub_vertical'].fillna('Unknown')

    # Normalize text
    df['company_name'] = df['company_name'].str.strip().str.title()
    df['sector']       = df['sector'].str.strip().str.title()
    df['city']         = df['city'].str.strip().str.title()
    df['stage']        = df['stage'].str.strip().str.title()

    # Clean amount
    df['amount_usd'] = (
        df['amount_usd']
        .astype(str)
        .str.replace(r'[$,]', '', regex=True)
        .str.strip()
    )
    df['amount_usd'] = pd.to_numeric(df['amount_usd'], errors='coerce')

    # Add source tag
    df['source'] = 'kaggle_2024'

    print(f"✅ Dataset 2 cleaned: {df.shape[0]} rows")
    return df


def clean_startups(df):
    """Clean Dataset 3 — Startups India Profiles"""
    df = df.copy()

    # Standardize column names
    df = df.rename(columns={
        'Name of the startup'   : 'company_name',
        'Sector'                : 'sector',
        'Location of company'   : 'city',
        'Company profile'       : 'company_profile',
        'Incubation Center'     : 'incubation_center'
    })

    # Clean nulls
    df['sector']           = df['sector'].fillna('Unknown')
    df['city']             = df['city'].fillna('Unknown')
    df['company_profile']  = df['company_profile'].fillna('')
    df['incubation_center']= df['incubation_center'].fillna('Unknown')

    # Normalize text
    df['company_name'] = df['company_name'].str.strip().str.title()
    df['sector']       = df['sector'].str.strip().str.title()
    df['city']         = df['city'].str.strip().str.title()

    print(f"✅ Dataset 3 cleaned: {df.shape[0]} rows")
    return df
