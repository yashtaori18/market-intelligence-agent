# src/processing/merger.py

import pandas as pd

# Standard columns for the combined funding dataframe
FUNDING_COLS = [
    'company_name', 'sector', 'sub_vertical',
    'city', 'investors', 'stage',
    'amount_usd', 'date', 'source'
]

def merge_datasets(funding_2020, funding_2024, startups_df):
    """
    Step 1: Stack funding datasets vertically
    Step 2: Left join with startup profiles on sector + city
    """

    # --- STEP 1: Stack Dataset 1 + Dataset 2 ---
    df1 = funding_2020[FUNDING_COLS]
    df2 = funding_2024[FUNDING_COLS]

    combined_funding = pd.concat([df1, df2], ignore_index=True)
    combined_funding = combined_funding.drop_duplicates(
        subset=['company_name', 'stage', 'amount_usd']
    )
    print(f"✅ Combined funding rows (after dedup): {combined_funding.shape[0]}")

    # --- STEP 2: Left join with startup profiles ---
    # Merge on sector + city (fuzzy enough to get partial matches)
    master = combined_funding.merge(
        startups_df[['company_name', 'sector', 'city',
                     'company_profile', 'incubation_center']],
        on=['company_name', 'sector'],
        how='left',
        suffixes=('', '_profile')
    )

    # Use city from funding data as primary; fill from profile if missing
    master['city'] = master['city'].combine_first(master.get('city_profile'))
    if 'city_profile' in master.columns:
        master = master.drop(columns=['city_profile'])

    master['company_profile']   = master['company_profile'].fillna('N/A')
    master['incubation_center'] = master['incubation_center'].fillna('N/A')

    print(f"✅ Master dataset shape: {master.shape[0]} rows, {master.shape[1]} columns")
    return master
