# -*- coding: utf-8 -*-
"""
Created on Mon Oct 14 10:21:33 2024

@author: ryanz
"""

from census import Census
import pandas as pd

# Define the list of variable names and their associated functions
variable_functions = {
    'ACS_PCT_HH_LIMIT_ENGLISH': 'calculate_pct_hh_limit_english',
    'ACS_PCT_CHILD_1FAM': 'calculate_pct_child_1fam',
    'ACS_PCT_HH_1PERS': 'calculate_pct_hh_1pers',
    'ACS_PCT_HH_ALONE_ABOVE65': 'calculate_pct_hh_alone_above65',
    'ACS_PCT_CONSTRUCT':'calculate_pct_construct',
    'ACS_PCT_MANUFACT':'calculate_pct_manufact',
    'ACS_PCT_RETAIL':'calculate_pct_retail',
    'ACS_PCT_TRANSPORT':'calculate_pct_transport',
    'ACS_PCT_UNEMPLOY':'calculate_pct_unemploy',
    'ACS_PCT_WHOLESALE':'calculate_pct_wholesale',
    'ACS_GINI_INDEX':'calculate_gini_index',
    'ACS_PCT_INC50':'calculate_pct_inc50',
    'ACS_PCT_HH_PUB_ASSIST':'calculate_pct_hh_pub_assist',
    'ACS_PCT_LT_HS': 'calculate_pct_lt_hs',
    'ACS_PCT_HH_NO_INTERNET':'calculate_pct_hh_no_internet',
    'ACS_PCT_10UNITS':'calculate_pct_10units',
    'ACS_PCT_1UP_PERS_1ROOM':'calculate_pct_1up_pers_1room',
    'ACS_PCT_HU_OIL':'calculate_pct_hu_oil',
    'ACS_PCT_HU_WOOD':'calculate_pct_hu_wood',
    'ACS_PCT_HU_KITCHEN':'calculate_pct_hu_kitchen',
    'ACS_PCT_HU_MOBILE_HOME':'calculate_pct_hu_mobile_home',
    'ACS_PCT_OWNER_HU_COST_50PCT':'calculate_pct_owner_hu_cost_50pct',
    'ACS_PCT_RENTER_HU_COST_50PCT':'calculate_pct_renter_hu_cost_50pct',
    'ACS_PCT_VACANT_HU':'calculate_pct_vacant_hu',
    'ACS_PCT_PUBL_TRANSIT':'calculate_pct_publ_transit',
    'ACS_PCT_TAXICAB_2WORK':'calculate_pct_taxicab_2work',
    'ACS_PCT_WALK_2WORK':'calculate_pct_walk_2work',
    'ACS_PCT_UNINSURED':'calculate_pct_uninsured',
    "ACS_PCT_PUB_COMMT_60MINUP":"calculate_pct_pub_commt_60minup",
    "ACS_PCT_WHITE_NONHISP":"calculate_pct_white_nonhisp",
    "ACS_PCT_AIAN_NONHISP":"calculate_pct_aian_nonhisp",
    "ACS_PCT_ASIAN_NONHISP":"calculate_pct_asian_nonhisp",
    "ACS_PCT_BLACK_NONHISP":"calculate_pct_black_nonhisp",
    "ACS_PCT_MULT_RACE_NONHISP":"calculate_pct_mult_race_nonhisp",
    "ACS_PCT_NHPI_NONHISP":"calculate_pct_nhpi_nonhisp",
    "ACS_PCT_OTHER_NONHISP":"calculate_pct_other_nonhisp",
    "ACS_PCT_HISPANIC":"calculate_pct_hispanic"
}

def calculate_pct_pub_commt_60minup(api_key, state_fips, unit_list, year):
    # Initialize Census API
    c = Census(api_key)
    # Variables for numerator (workers using public transit with 60+ minute commute) and denominator (total public transit users)
    numerator_var = 'B08134_070E'  # Workers using public transportation with 60+ minute commute
    denominator_var = 'B08134_061E'  # Total public transit users
    # Fetch data for Census Tracts in New York City for the given year (5-year ACS)
    data = c.acs5.state_county_blockgroup(
        [numerator_var, denominator_var], 
        state_fips=state_fips, 
        county_fips='*',  # All counties in NYC
        blockgroup='*',  # All census tracts in NYC
        year=year
    )
    # Convert to a pandas DataFrame
    df = pd.DataFrame(data)
    df['blockgroupfips'] = df['state'] + df['county'] + df['tract'] + df['block group']
    # Load the Census Tract list and ensure GEOID matches for merging
    unit_list["GEOID"] = unit_list["GEOID"].astype(str)
    # Merge the census data with the Census Tract list
    df1 = pd.merge(df, unit_list, left_on="blockgroupfips", right_on="GEOID", how="right")
    # Convert the variables to numeric types and fill NaNs with 0
    for var in [numerator_var, denominator_var]:
        df1[var] = pd.to_numeric(df1[var], errors='coerce').fillna(0)
    # Calculate the percentage of workers with 60+ minute commute using public transit
    df1['ACS_PCT_PUB_COMMT_60MINUP'] = (df1[numerator_var] / df1[denominator_var]) * 100
    # Return the final DataFrame with Census Tract FIPS and calculated percentage
    result_df = df1[['blockgroupfips', 'ACS_PCT_PUB_COMMT_60MINUP']]
    return result_df

def calculate_pct_white_nonhisp(api_key, state_fips, unit_list, year):
    # Initialize Census API
    c = Census(api_key)
    # Variables for numerator (White alone, not Hispanic) and denominator (total population)
    numerator_var = 'B03002_003E'  # White alone, not Hispanic
    denominator_var = 'B03002_001E'  # Total population
    # Fetch data for Census Tracts in New York City for the given year (5-year ACS)
    data = c.acs5.state_county_blockgroup(
        [numerator_var, denominator_var], 
        state_fips=state_fips, 
        county_fips='*',  # All counties in NYC
        blockgroup='*',  # All census tracts in NYC
        year=year
    )
    # Convert to a pandas DataFrame
    df = pd.DataFrame(data)
    df['blockgroupfips'] = df['state'] + df['county'] + df['tract'] + df['block group']
    # Load the Census Tract list and ensure GEOID matches for merging
    unit_list["GEOID"] = unit_list["GEOID"].astype(str)
    # Merge the census data with the Census Tract list
    df1 = pd.merge(df, unit_list, left_on="blockgroupfips", right_on="GEOID", how="right")
    # Convert the variables to numeric types and fill NaNs with 0
    for var in [numerator_var, denominator_var]:
        df1[var] = pd.to_numeric(df1[var], errors='coerce').fillna(0)
    # Calculate the percentage of non-Hispanic White population
    df1['ACS_PCT_WHITE_NONHISP'] = (df1[numerator_var] / df1[denominator_var]) * 100
    # Return the final DataFrame with Census Tract FIPS and calculated percentage
    result_df = df1[['blockgroupfips', 'ACS_PCT_WHITE_NONHISP']]
    return result_df

def calculate_pct_aian_nonhisp(api_key, state_fips, unit_list, year):
    # Initialize Census API
    c = Census(api_key)
    # Variables for numerator (American Indian and Alaska Native alone) and denominator (total population)
    numerator_var = 'B03002_005E'  # American Indian and Alaska Native alone
    denominator_var = 'B03002_001E'  # Total population
    # Fetch data for Census Tracts in New York City for the given year (5-year ACS)
    data = c.acs5.state_county_blockgroup(
        [numerator_var, denominator_var], 
        state_fips=state_fips, 
        county_fips='*',  # All counties in NYC
        blockgroup='*',  # All census tracts in NYC
        year=year
    )
    # Convert to a pandas DataFrame
    df = pd.DataFrame(data)
    df['blockgroupfips'] = df['state'] + df['county'] + df['tract'] + df['block group']
    # Load the Census Tract list and ensure GEOID matches for merging
    unit_list["GEOID"] = unit_list["GEOID"].astype(str)
    # Merge the census data with the Census Tract list
    df1 = pd.merge(df, unit_list, left_on="blockgroupfips", right_on="GEOID", how="right")
    # Convert the variables to numeric types and fill NaNs with 0
    for var in [numerator_var, denominator_var]:
        df1[var] = pd.to_numeric(df1[var], errors='coerce').fillna(0)
    # Calculate the percentage of American Indian and Alaska Native population
    df1['ACS_PCT_AIAN_NONHISP'] = (df1[numerator_var] / df1[denominator_var]) * 100
    # Return the final DataFrame with Census Tract FIPS and calculated percentage
    result_df = df1[['blockgroupfips', 'ACS_PCT_AIAN_NONHISP']]
    return result_df

def calculate_pct_asian_nonhisp(api_key, state_fips, unit_list, year):
    # Initialize Census API
    c = Census(api_key)
    # Variables for numerator (Asian alone) and denominator (total population)
    numerator_var = 'B03002_006E'  # Asian alone
    denominator_var = 'B03002_001E'  # Total population
    # Fetch data for Census Tracts in New York City for the given year (5-year ACS)
    data = c.acs5.state_county_blockgroup(
        [numerator_var, denominator_var], 
        state_fips=state_fips, 
        county_fips='*',  # All counties in NYC
        blockgroup='*',  # All census tracts in NYC
        year=year
    )
    # Convert to a pandas DataFrame
    df = pd.DataFrame(data)
    df['blockgroupfips'] = df['state'] + df['county'] + df['tract'] + df['block group']
    # Load the Census Tract list and ensure GEOID matches for merging
    unit_list["GEOID"] = unit_list["GEOID"].astype(str)
    # Merge the census data with the Census Tract list
    df1 = pd.merge(df, unit_list, left_on="blockgroupfips", right_on="GEOID", how="right")
    # Convert the variables to numeric types and fill NaNs with 0
    for var in [numerator_var, denominator_var]:
        df1[var] = pd.to_numeric(df1[var], errors='coerce').fillna(0)
    # Calculate the percentage of non-Hispanic Asian population
    df1['ACS_PCT_ASIAN_NONHISP'] = (df1[numerator_var] / df1[denominator_var]) * 100
    # Return the final DataFrame with Census Tract FIPS and calculated percentage
    result_df = df1[['blockgroupfips', 'ACS_PCT_ASIAN_NONHISP']]
    return result_df

def calculate_pct_black_nonhisp(api_key, state_fips, unit_list, year):
    # Initialize Census API
    c = Census(api_key)
    # Variables for numerator (Black or African American alone) and denominator (total population)
    numerator_var = 'B03002_004E'  # Black or African American alone
    denominator_var = 'B03002_001E'  # Total population

    # Fetch data for Census Tracts in New York City for the given year (5-year ACS)
    data = c.acs5.state_county_blockgroup(
        [numerator_var, denominator_var], 
        state_fips=state_fips, 
        county_fips='*',  # All counties in NYC
        blockgroup='*',  # All census tracts in NYC
        year=year
    )
    # Convert to a pandas DataFrame
    df = pd.DataFrame(data)
    df['blockgroupfips'] = df['state'] + df['county'] + df['tract'] + df['block group']
    # Load the Census Tract list and ensure GEOID matches for merging
    unit_list["GEOID"] = unit_list["GEOID"].astype(str)
    # Merge the census data with the Census Tract list
    df1 = pd.merge(df, unit_list, left_on="blockgroupfips", right_on="GEOID", how="right")
    # Convert the variables to numeric types and fill NaNs with 0
    for var in [numerator_var, denominator_var]:
        df1[var] = pd.to_numeric(df1[var], errors='coerce').fillna(0)
    # Calculate the percentage of non-Hispanic Black population
    df1['ACS_PCT_BLACK_NONHISP'] = (df1[numerator_var] / df1[denominator_var]) * 100
    # Return the final DataFrame with Census Tract FIPS and calculated percentage
    result_df = df1[['blockgroupfips', 'ACS_PCT_BLACK_NONHISP']]
    return result_df

def calculate_pct_mult_race_nonhisp(api_key, state_fips, unit_list, year):
    # Initialize Census API
    c = Census(api_key)
    # Variables for numerator (Two or more races) and denominator (total population)
    numerator_var = 'B03002_009E'  # Two or more races
    denominator_var = 'B03002_001E'  # Total population
    # Fetch data for Census Tracts in New York City for the given year (5-year ACS)
    data = c.acs5.state_county_blockgroup(
        [numerator_var, denominator_var], 
        state_fips=state_fips, 
        county_fips='*',  # All counties in NYC
        blockgroup='*',  # All census tracts in NYC
        year=year
    )
    # Convert to a pandas DataFrame
    df = pd.DataFrame(data)
    df['blockgroupfips'] = df['state'] + df['county'] + df['tract'] + df['block group']
    # Load the Census Tract list and ensure GEOID matches for merging
    unit_list["GEOID"] = unit_list["GEOID"].astype(str)
    # Merge the census data with the Census Tract list
    df1 = pd.merge(df, unit_list, left_on="blockgroupfips", right_on="GEOID", how="right")
    # Convert the variables to numeric types and fill NaNs with 0
    for var in [numerator_var, denominator_var]:
        df1[var] = pd.to_numeric(df1[var], errors='coerce').fillna(0)
    # Calculate the percentage of non-Hispanic population reporting multiple races
    df1['ACS_PCT_MULT_RACE_NONHISP'] = (df1[numerator_var] / df1[denominator_var]) * 100
    # Return the final DataFrame with Census Tract FIPS and calculated percentage
    result_df = df1[['blockgroupfips', 'ACS_PCT_MULT_RACE_NONHISP']]
    return result_df

def calculate_pct_nhpi_nonhisp(api_key, state_fips, unit_list, year):
    # Initialize Census API
    c = Census(api_key)
    # Variables for numerator (Native Hawaiian and Pacific Islander alone or in combination) and denominator (total population)
    numerator_var = 'B02012_001E'  # Total Native Hawaiian and Other Pacific Islander
    denominator_var = 'B01003_001E'  # Total population
    # Fetch data for Census Tracts in New York City for the given year (5-year ACS)
    data = c.acs5.state_county_blockgroup(
        [numerator_var, denominator_var],   # Fetch only the numerator; denominator is calculated elsewhere
        state_fips=state_fips, 
        county_fips='*',  # All counties in NYC
        blockgroup='*',  # All census tracts in NYC
        year=year
    )
    # Convert to a pandas DataFrame
    df = pd.DataFrame(data)
    df['blockgroupfips'] = df['state'] + df['county'] + df['tract'] + df['block group']
    # Load the Census Tract list and ensure GEOID matches for merging
    unit_list["GEOID"] = unit_list["GEOID"].astype(str)
    # Merge the census data with the Census Tract list
    df1 = pd.merge(df, unit_list, left_on="blockgroupfips", right_on="GEOID", how="right")
    # Convert the numerator to numeric types and fill NaNs with 0
    for var in [numerator_var, denominator_var]:
        df1[var] = pd.to_numeric(df1[var], errors='coerce').fillna(0)
    # Calculate the percentage of non-Hispanic Native Hawaiian population
    df1['ACS_PCT_NHPI_NONHISP'] = (df1[numerator_var] / df1[denominator_var]) * 100
    # Return the final DataFrame with Census Tract FIPS and calculated percentage
    result_df = df1[['blockgroupfips', 'ACS_PCT_NHPI_NONHISP']]
    return result_df

def calculate_pct_other_nonhisp(api_key, state_fips, unit_list, year):
    # Initialize Census API
    c = Census(api_key)
    # Variables for numerator (Some other race alone) and denominator (total population)
    numerator_var = 'B03002_008E'  # Some other race alone
    denominator_var = 'B03002_001E'  # Total population
    # Fetch data for Census Tracts in New York City for the given year (5-year ACS)
    data = c.acs5.state_county_blockgroup(
        [numerator_var, denominator_var], 
        state_fips=state_fips, 
        county_fips='*',  # All counties in NYC
        blockgroup='*',  # All census tracts in NYC
        year=year
    )
    # Convert to a pandas DataFrame
    df = pd.DataFrame(data)
    df['blockgroupfips'] = df['state'] + df['county'] + df['tract'] + df['block group']
    # Load the Census Tract list and ensure GEOID matches for merging
    unit_list["GEOID"] = unit_list["GEOID"].astype(str)
    # Merge the census data with the Census Tract list
    df1 = pd.merge(df, unit_list, left_on="blockgroupfips", right_on="GEOID", how="right")
    # Convert the variables to numeric types and fill NaNs with 0
    for var in [numerator_var, denominator_var]:
        df1[var] = pd.to_numeric(df1[var], errors='coerce').fillna(0)
    # Calculate the percentage of non-Hispanic population reporting some other race alone
    df1['ACS_PCT_OTHER_NONHISP'] = (df1[numerator_var] / df1[denominator_var]) * 100
    # Return the final DataFrame with Census Tract FIPS and calculated percentage
    result_df = df1[['blockgroupfips', 'ACS_PCT_OTHER_NONHISP']]
    return result_df

def calculate_pct_hispanic(api_key, state_fips, unit_list, year):
    # Initialize Census API
    c = Census(api_key)
    # Variables for numerator (Hispanic or Latino) and denominator (total population)
    numerator_var = 'B03002_012E'  # Hispanic or Latino
    denominator_var = 'B03002_001E'  # Total population
    # Fetch data for Census Tracts in New York City for the given year (5-year ACS)
    data = c.acs5.state_county_blockgroup(
        [numerator_var, denominator_var], 
        state_fips=state_fips, 
        county_fips='*',  # All counties in NYC
        blockgroup='*',  # All census tracts in NYC
        year=year
    )
    # Convert to a pandas DataFrame
    df = pd.DataFrame(data)
    df['blockgroupfips'] = df['state'] + df['county'] + df['tract'] + df['block group']
    # Load the Census Tract list and ensure GEOID matches for merging
    unit_list["GEOID"] = unit_list["GEOID"].astype(str)
    # Merge the census data with the Census Tract list
    df1 = pd.merge(df, unit_list, left_on="blockgroupfips", right_on="GEOID", how="right")
    # Convert the variables to numeric types and fill NaNs with 0
    for var in [numerator_var, denominator_var]:
        df1[var] = pd.to_numeric(df1[var], errors='coerce').fillna(0)
    # Calculate the percentage of population reporting Hispanic ethnicity
    df1['ACS_PCT_HISPANIC'] = (df1[numerator_var] / df1[denominator_var]) * 100
    # Return the final DataFrame with Census Tract FIPS and calculated percentage
    result_df = df1[['blockgroupfips', 'ACS_PCT_HISPANIC']]
    return result_df

def calculate_pct_uninsured(api_key, state_fips, unit_list, year):
    # Initialize Census API
    c = Census(api_key)
    # Variables for numerator (population with no health insurance) and denominator (total civilian noninstitutionalized population)
    numerator_vars = ['B27010_017E', 'B27010_033E', 'B27010_050E', 'B27010_066E']  # No health insurance for various age groups
    denominator_var = 'B27010_001E'  # Total civilian noninstitutionalized population
    # Fetch data for Census Tracts in New York City for the given year (5-year ACS)
    data = c.acs5.state_county_blockgroup(
        numerator_vars + [denominator_var], 
        state_fips=state_fips, 
        county_fips='*',  # All counties in NYC
        blockgroup='*',  # All census tracts in NYC
        year=year
    )
    # Convert to a pandas DataFrame
    df = pd.DataFrame(data)
    df['blockgroupfips'] = df['state'] + df['county'] + df['tract'] + df['block group']
    # Convert GEOID in unit_list to string for proper merging
    unit_list["GEOID"] = unit_list["GEOID"].astype(str)
    # Merge the census data with the Census Tract list
    df1 = pd.merge(df, unit_list, left_on="blockgroupfips", right_on="GEOID", how="right")
    # Convert the variables to numeric types and fill NaNs with 0
    for var in numerator_vars + [denominator_var]:
        df1[var] = pd.to_numeric(df1[var], errors='coerce').fillna(0)
    # Sum the numerator (population with no health insurance)
    df1['numerator'] = df1[numerator_vars].sum(axis=1)
    # Calculate the percentage of the population with no health insurance
    df1['ACS_PCT_UNINSURED'] = (df1['numerator'] / df1[denominator_var]) * 100
    # Return the final DataFrame with Census Tract FIPS and calculated percentage
    result_df = df1[['blockgroupfips', 'ACS_PCT_UNINSURED']]
    return result_df

def calculate_pct_walk_2work(api_key, state_fips, unit_list, year):
    # Initialize Census API
    c = Census(api_key)
    # Variables for numerator (workers walking to work) and denominator (total workers 16+ not working from home)
    numerator_var = 'B08134_101E'  # Walked
    denominator_var = 'B08134_001E'  # Total workers 16+ not working from home
    # Fetch data for Census Tracts in New York City for the given year (5-year ACS)
    data = c.acs5.state_county_blockgroup(
        [numerator_var, denominator_var], 
        state_fips=state_fips, 
        county_fips='*',  # All counties in NYC
        blockgroup='*',  # All census tracts in NYC
        year=year
    )
    # Convert to a pandas DataFrame
    df = pd.DataFrame(data)
    df['blockgroupfips'] = df['state'] + df['county'] + df['tract'] + df['block group']
    # Convert GEOID in unit_list to string for proper merging
    unit_list["GEOID"] = unit_list["GEOID"].astype(str)
    # Merge the census data with the Census Tract list
    df1 = pd.merge(df, unit_list, left_on="blockgroupfips", right_on="GEOID", how="right")
    # Convert the variables to numeric types and fill NaNs with 0
    for var in [numerator_var, denominator_var]:
        df1[var] = pd.to_numeric(df1[var], errors='coerce').fillna(0)
    # Calculate the percentage of workers walking to work
    df1['ACS_PCT_WALK_2WORK'] = (df1[numerator_var] / df1[denominator_var]) * 100
    # Return the final DataFrame with Census Tract FIPS and calculated percentage
    result_df = df1[['blockgroupfips', 'ACS_PCT_WALK_2WORK']]
    return result_df

def calculate_pct_taxicab_2work(api_key, state_fips, unit_list, year):
    # Initialize Census API
    c = Census(api_key)
    # Variables for numerator (workers taking taxicab, motorcycle, bicycle, or other means) and denominator (total workers 16+ not working from home)
    numerator_var = 'B08134_111E'  # Taxicab, motorcycle, bicycle, or other means
    denominator_var = 'B08134_001E'  # Total workers 16+ not working from home
    # Fetch data for Census Tracts in New York City for the given year (5-year ACS)
    data = c.acs5.state_county_blockgroup(
        [numerator_var, denominator_var], 
        state_fips=state_fips, 
        county_fips='*',  # All counties in NYC
        blockgroup='*',  # All census tracts in NYC
        year=year
    )
    # Convert to a pandas DataFrame
    df = pd.DataFrame(data)
    df['blockgroupfips'] = df['state'] + df['county'] + df['tract'] + df['block group']
    # Convert GEOID in unit_list to string for proper merging
    unit_list["GEOID"] = unit_list["GEOID"].astype(str)
    # Merge the census data with the Census Tract list
    df1 = pd.merge(df, unit_list, left_on="blockgroupfips", right_on="GEOID", how="right")
    # Convert the variables to numeric types and fill NaNs with 0
    for var in [numerator_var, denominator_var]:
        df1[var] = pd.to_numeric(df1[var], errors='coerce').fillna(0)
    # Calculate the percentage of workers taking taxicab, motorcycle, bicycle, or other means
    df1['ACS_PCT_TAXICAB_2WORK'] = (df1[numerator_var] / df1[denominator_var]) * 100
    # Return the final DataFrame with Census Tract FIPS and calculated percentage
    result_df = df1[['blockgroupfips', 'ACS_PCT_TAXICAB_2WORK']]
    return result_df

def calculate_pct_publ_transit(api_key, state_fips, unit_list, year):
    # Initialize Census API
    c = Census(api_key)
    # Variables for numerator (workers taking public transportation excluding taxicab) and denominator (total workers 16+ not working from home)
    numerator_var = 'B08134_061E'  # Public transportation excluding taxicab
    denominator_var = 'B08134_001E'  # Total workers 16+ not working from home
    # Fetch data for Census Tracts in New York City for the given year (5-year ACS)
    data = c.acs5.state_county_blockgroup(
        [numerator_var, denominator_var], 
        state_fips=state_fips, 
        county_fips='*',  # All counties in NYC
        blockgroup='*',  # All census tracts in NYC
        year=year
    )
    # Convert to a pandas DataFrame
    df = pd.DataFrame(data)
    df['blockgroupfips'] = df['state'] + df['county'] + df['tract'] + df['block group']
    # Convert GEOID in unit_list to string for proper merging
    unit_list["GEOID"] = unit_list["GEOID"].astype(str)
    # Merge the census data with the Census Tract list
    df1 = pd.merge(df, unit_list, left_on="blockgroupfips", right_on="GEOID", how="right")
    # Convert the variables to numeric types and fill NaNs with 0
    for var in [numerator_var, denominator_var]:
        df1[var] = pd.to_numeric(df1[var], errors='coerce').fillna(0)
    # Calculate the percentage of workers taking public transportation excluding taxicab
    df1['ACS_PCT_PUBL_TRANSIT'] = (df1[numerator_var] / df1[denominator_var]) * 100
    # Return the final DataFrame with Census Tract FIPS and calculated percentage
    result_df = df1[['blockgroupfips', 'ACS_PCT_PUBL_TRANSIT']]
    return result_df

def calculate_pct_vacant_hu(api_key, state_fips, unit_list, year):
    # Initialize Census API
    c = Census(api_key)
    # Variables for numerator (vacant housing units) and denominator (total housing units)
    numerator_var = 'B25002_003E'  # Vacant housing units
    denominator_var = 'B25002_001E'  # Total housing units
    # Fetch data for Census Tracts in New York City for the given year (5-year ACS)
    data = c.acs5.state_county_blockgroup(
        [numerator_var, denominator_var], 
        state_fips=state_fips, 
        county_fips='*',  # All counties in NYC
        blockgroup='*',  # All census tracts in NYC
        year=year
    )
    # Convert to a pandas DataFrame
    df = pd.DataFrame(data)
    df['blockgroupfips'] = df['state'] + df['county'] + df['tract'] + df['block group']
    # Convert GEOID in unit_list to string for proper merging
    unit_list["GEOID"] = unit_list["GEOID"].astype(str)
    # Merge the census data with the Census Tract list
    df1 = pd.merge(df, unit_list, left_on="blockgroupfips", right_on="GEOID", how="right")
    # Convert the variables to numeric types and fill NaNs with 0
    for var in [numerator_var, denominator_var]:
        df1[var] = pd.to_numeric(df1[var], errors='coerce').fillna(0)
    # Calculate the percentage of vacant housing units
    df1['ACS_PCT_VACANT_HU'] = (df1[numerator_var] / df1[denominator_var]) * 100
    # Return the final DataFrame with Census Tract FIPS and calculated percentage
    result_df = df1[['blockgroupfips', 'ACS_PCT_VACANT_HU']]
    return result_df

def calculate_pct_renter_hu_cost_50pct(api_key, state_fips, unit_list, year):
    # Initialize Census API
    c = Census(api_key)
    # Variables for numerator (renter units with costs equal to 50 percent or more of household income)
    numerator_var = 'B25070_010E'  # 50.0 percent or more
    # Variables for denominator (total renter-occupied housing units excluding "Not computed")
    denominator_vars = ['B25070_001E', 'B25070_011E']
    # Fetch data for Census Tracts in New York City for the given year (5-year ACS)
    data = c.acs5.state_county_blockgroup(
        [numerator_var] + denominator_vars, 
        state_fips=state_fips, 
        county_fips='*',  # All counties in NYC
        blockgroup='*',  # All census tracts in NYC
        year=year
    )
    # Convert to a pandas DataFrame
    df = pd.DataFrame(data)
    df['blockgroupfips'] = df['state'] + df['county'] + df['tract'] + df['block group']
    # Convert GEOID in unit_list to string for proper merging
    unit_list["GEOID"] = unit_list["GEOID"].astype(str)
    # Merge the census data with the Census Tract list
    df1 = pd.merge(df, unit_list, left_on="blockgroupfips", right_on="GEOID", how="right")
    # Convert the variables to numeric types and fill NaNs with 0
    for var in [numerator_var] + denominator_vars:
        df1[var] = pd.to_numeric(df1[var], errors='coerce').fillna(0)
    # Calculate numerator (renter units with costs 50 percent or more)
    df1['numerator'] = df1[numerator_var]
    # Calculate denominator (total renter-occupied housing units excluding "Not computed")
    df1['denominator'] = df1['B25070_001E'] - df1['B25070_011E']
    # Calculate the percentage of renter-occupied units with costs 50 percent or more of household income
    df1['ACS_PCT_RENTER_HU_COST_50PCT'] = (df1['numerator'] / df1['denominator']) * 100
    # Return the final DataFrame with Census Tract FIPS and calculated percentage
    result_df = df1[['blockgroupfips', 'ACS_PCT_RENTER_HU_COST_50PCT']]
    return result_df

def calculate_pct_owner_hu_cost_50pct(api_key, state_fips, unit_list, year):
    # Initialize Census API
    c = Census(api_key)
    # Variables for numerator (housing units with costs equal to 50 percent or more of household income)
    numerator_vars = ['B25091_011E', 'B25091_022E']  # 50.0 percent or more
    # Variables for denominator (total owner-occupied housing units with a mortgage)
    denominator_vars = ['B25091_002E', 'B25091_012E', 'B25091_013E', 'B25091_023E']
    # Fetch data for Census Tracts in New York City for the given year (5-year ACS)
    data = c.acs5.state_county_blockgroup(
        numerator_vars + denominator_vars, 
        state_fips=state_fips, 
        county_fips='*',  # All counties in NYC
        blockgroup='*',  # All census tracts in NYC
        year=year
    )
    # Convert to a pandas DataFrame
    df = pd.DataFrame(data)
    df['blockgroupfips'] = df['state'] + df['county'] + df['tract'] + df['block group']
    # Convert GEOID in unit_list to string for proper merging
    unit_list["GEOID"] = unit_list["GEOID"].astype(str)
    # Merge the census data with the Census Tract list
    df1 = pd.merge(df, unit_list, left_on="blockgroupfips", right_on="GEOID", how="right")
    # Convert the variables to numeric types and fill NaNs with 0
    for var in numerator_vars + denominator_vars:
        df1[var] = pd.to_numeric(df1[var], errors='coerce').fillna(0)
    # Calculate numerator (units with selected costs 50 percent or more)
    df1['numerator'] = df1[numerator_vars].sum(axis=1)
    # Calculate denominator (total owner-occupied housing units with a mortgage)
    df1['denominator'] = (df1['B25091_002E'] - df1['B25091_012E']) + (df1['B25091_013E'] - df1['B25091_023E'])
    # Calculate the percentage of owner-occupied units with costs 50 percent or more of household income
    df1['ACS_PCT_OWNER_HU_COST_50PCT'] = (df1['numerator'] / df1['denominator']) * 100
    # Return the final DataFrame with Census Tract FIPS and calculated percentage
    result_df = df1[['blockgroupfips', 'ACS_PCT_OWNER_HU_COST_50PCT']]
    return result_df

def calculate_pct_hu_mobile_home(api_key, state_fips, unit_list, year):
    # Initialize Census API
    c = Census(api_key)
    # Variables for numerator (mobile home units) and denominator (total housing units)
    numerator_var = 'B25024_010E'  # Mobile home
    denominator_var = 'B25024_001E'  # Total housing unit
    # Fetch data for Census Tracts in New York City for the given year (5-year ACS)
    data = c.acs5.state_county_blockgroup(
        [numerator_var, denominator_var], 
        state_fips=state_fips, 
        county_fips='*',  # All counties in NYC
        blockgroup='*',  # All census tracts in NYC
        year=year
    )
    # Convert to a pandas DataFrame
    df = pd.DataFrame(data)
    df['blockgroupfips'] = df['state'] + df['county'] + df['tract'] + df['block group']
    # Convert GEOID in unit_list to string for proper merging
    unit_list["GEOID"] = unit_list["GEOID"].astype(str)
    # Merge the census data with the Census Tract list
    df1 = pd.merge(df, unit_list, left_on="blockgroupfips", right_on="GEOID", how="right")
    # Convert the variables to numeric types and fill NaNs with 0
    for var in [numerator_var, denominator_var]:
        df1[var] = pd.to_numeric(df1[var], errors='coerce').fillna(0)
    # Calculate the percentage of housing units that are mobile homes
    df1['ACS_PCT_HU_MOBILE_HOME'] = (df1[numerator_var] / df1[denominator_var]) * 100
    # Return the final DataFrame with Census Tract FIPS and calculated percentage
    result_df = df1[['blockgroupfips', 'ACS_PCT_HU_MOBILE_HOME']]
    return result_df

def calculate_pct_hu_kitchen(api_key, state_fips, unit_list, year):
    # Initialize Census API
    c = Census(api_key)
    # Variables for numerator (housing units lacking complete kitchen facilities) and denominator (total housing units)
    numerator_var = 'B25051_003E'  # Lacking complete kitchen facilities
    denominator_var = 'B25051_001E'  # Total housing units
    # Fetch data for Census Tracts in New York City for the given year (5-year ACS)
    data = c.acs5.state_county_blockgroup(
        [numerator_var, denominator_var], 
        state_fips=state_fips, 
        county_fips='*',  # All counties in NYC
        blockgroup='*',  # All census tracts in NYC
        year=year
    )
    # Convert to a pandas DataFrame
    df = pd.DataFrame(data)
    df['blockgroupfips'] = df['state'] + df['county'] + df['tract'] + df['block group']
    # Convert GEOID in unit_list to string for proper merging
    unit_list["GEOID"] = unit_list["GEOID"].astype(str)
    # Merge the census data with the Census Tract list
    df1 = pd.merge(df, unit_list, left_on="blockgroupfips", right_on="GEOID", how="right")
    # Convert the variables to numeric types and fill NaNs with 0
    for var in [numerator_var, denominator_var]:
        df1[var] = pd.to_numeric(df1[var], errors='coerce').fillna(0)
    # Calculate the percentage of housing units lacking complete kitchen facilities
    df1['ACS_PCT_HU_KITCHEN'] = (df1[numerator_var] / df1[denominator_var]) * 100
    # Return the final DataFrame with Census Tract FIPS and calculated percentage
    result_df = df1[['blockgroupfips', 'ACS_PCT_HU_KITCHEN']]
    return result_df

def calculate_pct_hu_wood(api_key, state_fips, unit_list, year):
    # Initialize Census API
    c = Census(api_key)
    # Variables for numerator (housing units with wood heating) and denominator (total occupied housing units)
    numerator_vars = ['B25117_008E', 'B25117_018E']  # Owner occupied: Wood and Renter occupied: Wood
    denominator_var = 'B25117_001E'  # Total occupied housing units
    # Fetch data for Census Tracts in New York City for the given year (5-year ACS)
    data = c.acs5.state_county_blockgroup(
        numerator_vars + [denominator_var], 
        state_fips=state_fips, 
        county_fips='*',  # All counties in NYC
        blockgroup='*',  # All census tracts in NYC
        year=year
    )
    # Convert to a pandas DataFrame
    df = pd.DataFrame(data)
    df['blockgroupfips'] = df['state'] + df['county'] + df['tract'] + df['block group']
    # Convert GEOID in unit_list to string for proper merging
    unit_list["GEOID"] = unit_list["GEOID"].astype(str)
    # Merge the census data with the Census Tract list
    df1 = pd.merge(df, unit_list, left_on="blockgroupfips", right_on="GEOID", how="right")
    # Convert the variables to numeric types and fill NaNs with 0
    for var in numerator_vars + [denominator_var]:
        df1[var] = pd.to_numeric(df1[var], errors='coerce').fillna(0)
    # Sum the numerator (housing units with wood heating)
    df1['numerator'] = df1[numerator_vars].sum(axis=1)
    # Calculate the percentage of occupied housing units with wood heating
    df1['ACS_PCT_HU_WOOD'] = (df1['numerator'] / df1[denominator_var]) * 100
    # Return the final DataFrame with Census Tract FIPS and calculated percentage
    result_df = df1[['blockgroupfips', 'ACS_PCT_HU_WOOD']]
    return result_df

def calculate_pct_hu_oil(api_key, state_fips, unit_list, year):
    # Initialize Census API
    c = Census(api_key)
    # Variables for numerator (housing units with fuel oil heating) and denominator (total occupied housing units)
    numerator_vars = ['B25117_006E', 'B25117_016E']  # Owner occupied: Fuel oil, kerosene etc. and Renter occupied: Fuel oil, kerosene etc.
    denominator_var = 'B25117_001E'  # Total occupied housing units
    # Fetch data for Census Tracts in New York City for the given year (5-year ACS)
    data = c.acs5.state_county_blockgroup(
        numerator_vars + [denominator_var], 
        state_fips=state_fips, 
        county_fips='*',  # All counties in NYC
        blockgroup='*',  # All census tracts in NYC
        year=year
    )
    # Convert to a pandas DataFrame
    df = pd.DataFrame(data)
    df['blockgroupfips'] = df['state'] + df['county'] + df['tract'] + df['block group']
    # Convert GEOID in unit_list to string for proper merging
    unit_list["GEOID"] = unit_list["GEOID"].astype(str)
    # Merge the census data with the Census Tract list
    df1 = pd.merge(df, unit_list, left_on="blockgroupfips", right_on="GEOID", how="right")
    # Convert the variables to numeric types and fill NaNs with 0
    for var in numerator_vars + [denominator_var]:
        df1[var] = pd.to_numeric(df1[var], errors='coerce').fillna(0)
    # Sum the numerator (housing units with fuel oil heating)
    df1['numerator'] = df1[numerator_vars].sum(axis=1)
    # Calculate the percentage of occupied housing units with fuel oil heating
    df1['ACS_PCT_HU_OIL'] = (df1['numerator'] / df1[denominator_var]) * 100
    # Return the final DataFrame with Census Tract FIPS and calculated percentage
    result_df = df1[['blockgroupfips', 'ACS_PCT_HU_OIL']]
    return result_df

def calculate_pct_1up_pers_1room(api_key, state_fips, unit_list, year):
    # Initialize Census API
    c = Census(api_key)
    # Variables for numerator (housing units with more than one occupant per room) and denominator (total occupied housing units)
    numerator_vars = [
        'B25014_005E', 'B25014_006E', 'B25014_007E',  # Owner occupied: 1.01 to 1.50, 1.51 to 2.00, 2.01 or more occupants per room
        'B25014_011E', 'B25014_012E', 'B25014_013E'   # Renter occupied: 1.01 to 1.50, 1.51 to 2.00, 2.01 or more occupants per room
    ]
    denominator_var = 'B25014_001E'  # Total occupied housing units
    # Fetch data for Census Tracts in New York City for the given year (5-year ACS)
    data = c.acs5.state_county_blockgroup(
        numerator_vars + [denominator_var], 
        state_fips=state_fips, 
        county_fips='*',  # All counties in NYC
        blockgroup='*',  # All census tracts in NYC
        year=year
    )
    # Convert to a pandas DataFrame
    df = pd.DataFrame(data)
    df['blockgroupfips'] = df['state'] + df['county'] + df['tract'] + df['block group']
    # Convert GEOID in unit_list to string for proper merging
    unit_list["GEOID"] = unit_list["GEOID"].astype(str)
    # Merge the census data with the Census Tract list
    df1 = pd.merge(df, unit_list, left_on="blockgroupfips", right_on="GEOID", how="right")
    # Convert the variables to numeric types and fill NaNs with 0
    for var in numerator_vars + [denominator_var]:
        df1[var] = pd.to_numeric(df1[var], errors='coerce').fillna(0)
    # Sum the numerator (housing units with more than one occupant per room)
    df1['numerator'] = df1[numerator_vars].sum(axis=1)
    # Calculate the percentage of housing units with more than one occupant per room
    df1['ACS_PCT_1UP_PERS_1ROOM'] = (df1['numerator'] / df1[denominator_var]) * 100
    # Return the final DataFrame with Census Tract FIPS and calculated percentage
    result_df = df1[['blockgroupfips', 'ACS_PCT_1UP_PERS_1ROOM']]
    return result_df

def calculate_pct_10units(api_key, state_fips, unit_list, year):
    # Initialize Census API
    c = Census(api_key)
    # Variables for numerator (housing in structures with 10 or more units) and denominator (total housing units)
    numerator_vars = ['B25024_007E', 'B25024_008E', 'B25024_009E']  # 10 to 19 units, 20 to 49 units, 50 or more units
    denominator_var = 'B25024_001E'  # Total housing units
    # Fetch data for Census Tracts in New York City for the given year (5-year ACS)
    data = c.acs5.state_county_blockgroup(
        numerator_vars + [denominator_var], 
        state_fips=state_fips, 
        county_fips='*',  # All counties in NYC
        blockgroup='*',  # All census tracts in NYC
        year=year
    )
    # Convert to a pandas DataFrame
    df = pd.DataFrame(data)
    df['blockgroupfips'] = df['state'] + df['county'] + df['tract'] + df['block group']
    # Convert GEOID in unit_list to string for proper merging
    unit_list["GEOID"] = unit_list["GEOID"].astype(str)
    # Merge the census data with the Census Tract list
    df1 = pd.merge(df, unit_list, left_on="blockgroupfips", right_on="GEOID", how="right")
    # Convert the variables to numeric types and fill NaNs with 0
    for var in numerator_vars + [denominator_var]:
        df1[var] = pd.to_numeric(df1[var], errors='coerce').fillna(0)
    # Sum the numerator (housing in structures with 10 or more units)
    df1['numerator'] = df1[numerator_vars].sum(axis=1)
    # Calculate the percentage of housing in structures with 10 or more units
    df1['ACS_PCT_10UNITS'] = (df1['numerator'] / df1[denominator_var]) * 100
    # Return the final DataFrame with Census Tract FIPS and calculated percentage
    result_df = df1[['blockgroupfips', 'ACS_PCT_10UNITS']]
    return result_df

def calculate_pct_hh_no_internet(api_key, state_fips, unit_list, year):
    # Initialize Census API
    c = Census(api_key)
    # Variables for numerator (households with no internet access) and denominator (total households)
    numerator_var = 'B28002_013E'  # No Internet Access
    denominator_var = 'B28002_001E'  # Total households
    # Fetch data for Census Tracts in New York City for the given year (5-year ACS)
    data = c.acs5.state_county_blockgroup(
        [numerator_var, denominator_var], 
        state_fips=state_fips, 
        county_fips='*',  # All counties in NYC
        blockgroup='*',  # All census tracts in NYC
        year=year
    )
    # Convert to a pandas DataFrame
    df = pd.DataFrame(data)
    df['blockgroupfips'] = df['state'] + df['county'] + df['tract'] + df['block group']
    # Convert GEOID in unit_list to string for proper merging
    unit_list["GEOID"] = unit_list["GEOID"].astype(str)
    # Merge the census data with the Census Tract list
    df1 = pd.merge(df, unit_list, left_on="blockgroupfips", right_on="GEOID", how="right")
    # Convert the variables to numeric types and fill NaNs with 0
    for var in [numerator_var, denominator_var]:
        df1[var] = pd.to_numeric(df1[var], errors='coerce').fillna(0)
    # Calculate the percentage of households with no internet access
    df1['ACS_PCT_HH_NO_INTERNET'] = (df1[numerator_var] / df1[denominator_var]) * 100
    # Return the final DataFrame with Census Tract FIPS and calculated percentage
    result_df = df1[['blockgroupfips', 'ACS_PCT_HH_NO_INTERNET']]
    return result_df

def calculate_pct_lt_hs(api_key, state_fips, unit_list, year):
    # Initialize Census API
    c = Census(api_key)
    # Variables for numerator (population with less than high school education) and denominator (total population age 25 and over)
    numerator_vars = [
        'B15003_002E', 'B15003_003E', 'B15003_004E', 'B15003_005E', 'B15003_006E',
        'B15003_007E', 'B15003_008E', 'B15003_009E', 'B15003_010E', 'B15003_011E',
        'B15003_012E', 'B15003_013E', 'B15003_014E', 'B15003_015E', 'B15003_016E'
    ]
    denominator_var = 'B15003_001E'  # Total population age 25 and over
    # Fetch data for Census Tracts in New York City for the given year (5-year ACS)
    data = c.acs5.state_county_blockgroup(
        numerator_vars + [denominator_var], 
        state_fips=state_fips, 
        county_fips='*',  # All counties in NYC
        blockgroup='*',  # All census tracts in NYC
        year=year
    )
    # Convert to a pandas DataFrame
    df = pd.DataFrame(data)
    df['blockgroupfips'] = df['state'] + df['county'] + df['tract'] + df['block group']
    # Convert GEOID in unit_list to string for proper merging
    unit_list["GEOID"] = unit_list["GEOID"].astype(str)
    # Merge the census data with the Census Tract list
    df1 = pd.merge(df, unit_list, left_on="blockgroupfips", right_on="GEOID", how="right")
    # Convert the variables to numeric types and fill NaNs with 0
    for var in numerator_vars + [denominator_var]:
        df1[var] = pd.to_numeric(df1[var], errors='coerce').fillna(0)
    # Sum the numerator (population with less than high school education)
    df1['numerator'] = df1[numerator_vars].sum(axis=1)
    # Calculate the percentage of population with less than high school education
    df1['ACS_PCT_LT_HS'] = (df1['numerator'] / df1[denominator_var]) * 100
    # Return the final DataFrame with Census Tract FIPS and calculated percentage
    result_df = df1[['blockgroupfips', 'ACS_PCT_LT_HS']]
    return result_df

def calculate_pct_hh_pub_assist(api_key, state_fips, unit_list, year):
    # Initialize Census API
    c = Census(api_key)
    # Variables for numerator (households with public assistance income) and denominator (total households)
    numerator_var = 'B19058_002E'  # Households with Public Assistance Income
    denominator_var = 'B19058_001E'  # Total households
    # Fetch data for Census Tracts in New York City for the given year (5-year ACS)
    data = c.acs5.state_county_blockgroup(
        [numerator_var, denominator_var], 
        state_fips=state_fips, 
        county_fips='*',  # All counties in NYC
        blockgroup='*',  # All census tracts in NYC
        year=year
    )
    # Convert to a pandas DataFrame
    df = pd.DataFrame(data)
    df['blockgroupfips'] = df['state'] + df['county'] + df['tract'] + df['block group']
    # Convert GEOID in unit_list to string for proper merging
    unit_list["GEOID"] = unit_list["GEOID"].astype(str)
    # Merge the census data with the Census Tract list
    df1 = pd.merge(df, unit_list, left_on="blockgroupfips", right_on="GEOID", how="right")
    # Convert the variables to numeric types and fill NaNs with 0
    for var in [numerator_var, denominator_var]:
        df1[var] = pd.to_numeric(df1[var], errors='coerce').fillna(0)
    # Calculate the percentage of households with public assistance income or food stamps/SNAP
    df1['ACS_PCT_HH_PUB_ASSIST'] = (df1[numerator_var] / df1[denominator_var]) * 100
    # Return the final DataFrame with Census Tract FIPS and calculated percentage
    result_df = df1[['blockgroupfips', 'ACS_PCT_HH_PUB_ASSIST']]
    return result_df

def calculate_pct_inc50(api_key, state_fips, unit_list, year):
    # Initialize Census API
    c = Census(api_key)
    # Variables for numerator (population with income to poverty ratio under 0.50) and denominator (total population for whom poverty status is determined)
    numerator_vars = [
        'B17024_003E', 'B17024_016E', 'B17024_029E', 'B17024_042E', 
        'B17024_055E', 'B17024_068E', 'B17024_081E', 'B17024_094E', 
        'B17024_107E', 'B17024_120E'
    ]
    denominator_var = 'B17024_001E'  # Total population for whom poverty status is determined
    # Fetch data for Census Tracts in New York City for the given year (5-year ACS)
    data = c.acs5.state_county_blockgroup(
        numerator_vars + [denominator_var], 
        state_fips=state_fips, 
        county_fips='*',  # All counties in NYC
        blockgroup='*',  # All census tracts in NYC
        year=year
    )
    # Convert to a pandas DataFrame
    df = pd.DataFrame(data)
    df['blockgroupfips'] = df['state'] + df['county'] + df['tract'] + df['block group']
    # Convert GEOID in unit_list to string for proper merging
    unit_list["GEOID"] = unit_list["GEOID"].astype(str)
    # Merge the census data with the Census Tract list
    df1 = pd.merge(df, unit_list, left_on="blockgroupfips", right_on="GEOID", how="right")
    # Convert the variables to numeric types and fill NaNs with 0
    for var in numerator_vars + [denominator_var]:
        df1[var] = pd.to_numeric(df1[var], errors='coerce').fillna(0)
    # Sum the numerator (population with income to poverty ratio under 0.50)
    df1['numerator'] = df1[numerator_vars].sum(axis=1)
    # Calculate the percentage of population with income to poverty ratio under 0.50
    df1['ACS_PCT_INC50'] = (df1['numerator'] / df1[denominator_var]) * 100
    # Return the final DataFrame with Census Tract FIPS and calculated percentage
    result_df = df1[['blockgroupfips', 'ACS_PCT_INC50']]
    return result_df

def calculate_gini_index(api_key, state_fips, unit_list, year):
    # Initialize Census API
    c = Census(api_key)
    # Variable for Gini Index
    gini_var = 'B19083_001E'  # Gini Index of income inequality
    # Fetch data for Census Tracts in New York City for the given year (5-year ACS)
    data = c.acs5.state_county_blockgroup(
        [gini_var], 
        state_fips=state_fips, 
        county_fips='*',  # All counties in NYC
        blockgroup='*',  # All census tracts in NYC
        year=year
    )
    # Convert to a pandas DataFrame
    df = pd.DataFrame(data)
    df['blockgroupfips'] = df['state'] + df['county'] + df['tract'] + df['block group']
    # Convert GEOID in unit_list to string for proper merging
    unit_list["GEOID"] = unit_list["GEOID"].astype(str)
    # Merge the census data with the Census Tract list
    df1 = pd.merge(df, unit_list, left_on="blockgroupfips", right_on="GEOID", how="right")
    # Convert the Gini index to numeric type and fill NaNs with 0
    df1[gini_var] = pd.to_numeric(df1[gini_var], errors='coerce').fillna(0)
    # Rename the column for clarity
    df1.rename(columns={gini_var: 'ACS_GINI_INDEX'}, inplace=True)
    # Return the final DataFrame with Census Tract FIPS and Gini Index
    result_df = df1[['blockgroupfips', 'ACS_GINI_INDEX']]
    return result_df

def calculate_pct_wholesale(api_key, state_fips, unit_list, year):
    # Initialize Census API
    c = Census(api_key)
    # Variables for numerator (employed in wholesale trade) and denominator (total employed population)
    numerator_vars = ['C24030_008E', 'C24030_035E']  # Male: Wholesale trade and Female: Wholesale trade
    denominator_var = 'C24030_001E'  # Total civilian employed population 16 years and over
    # Fetch data for Census Tracts in New York City for the given year (5-year ACS)
    data = c.acs5.state_county_blockgroup(
        numerator_vars + [denominator_var], 
        state_fips=state_fips, 
        county_fips='*',  # All counties in NYC
        blockgroup='*',  # All census tracts in NYC
        year=year
    )
    # Convert to a pandas DataFrame
    df = pd.DataFrame(data)
    df['blockgroupfips'] = df['state'] + df['county'] + df['tract'] + df['block group']
    # Convert GEOID in unit_list to string for proper merging
    unit_list["GEOID"] = unit_list["GEOID"].astype(str)
    # Merge the census data with the Census Tract list
    df1 = pd.merge(df, unit_list, left_on="blockgroupfips", right_on="GEOID", how="right")
    # Convert the variables to numeric types and fill NaNs with 0
    for var in numerator_vars + [denominator_var]:
        df1[var] = pd.to_numeric(df1[var], errors='coerce').fillna(0)
    # Sum the numerator (male and female employed in wholesale trade)
    df1['numerator'] = df1[numerator_vars].sum(axis=1)
    # Calculate the percentage of employed working in wholesale trade
    df1['ACS_PCT_WHOLESALE'] = (df1['numerator'] / df1[denominator_var]) * 100
    # Return the final DataFrame with Census Tract FIPS and calculated percentage
    result_df = df1[['blockgroupfips', 'ACS_PCT_WHOLESALE']]
    return result_df

def calculate_pct_unemploy(api_key, state_fips, unit_list, year):
    # Initialize Census API
    c = Census(api_key)
    # Variables for numerator (unemployed population) and denominator (total population in civilian labor force)
    numerator_var = 'B23025_005E'  # Unemployed in civilian labor force
    denominator_var = 'B23025_003E'  # Total population in civilian labor force
    # Fetch data for Census Tracts in New York City for the given year (5-year ACS)
    data = c.acs5.state_county_blockgroup(
        [numerator_var, denominator_var], 
        state_fips=state_fips, 
        county_fips='*',  # All counties in NYC
        blockgroup='*',  # All census tracts in NYC
        year=year
    )
    # Convert to a pandas DataFrame
    df = pd.DataFrame(data)
    df['blockgroupfips'] = df['state'] + df['county'] + df['tract'] + df['block group']
    # Convert GEOID in unit_list to string for proper merging
    unit_list["GEOID"] = unit_list["GEOID"].astype(str)
    # Merge the census data with the Census Tract list
    df1 = pd.merge(df, unit_list, left_on="blockgroupfips", right_on="GEOID", how="right")
    # Convert the variables to numeric types and fill NaNs with 0
    for var in [numerator_var, denominator_var]:
        df1[var] = pd.to_numeric(df1[var], errors='coerce').fillna(0)
    # Calculate the percentage of unemployed population
    df1['ACS_PCT_UNEMPLOY'] = (df1[numerator_var] / df1[denominator_var]) * 100
    # Return the final DataFrame with Census Tract FIPS and calculated percentage
    result_df = df1[['blockgroupfips', 'ACS_PCT_UNEMPLOY']]
    return result_df

def calculate_pct_transport(api_key, state_fips, unit_list, year):
    # Initialize Census API
    c = Census(api_key)
    # Variables for numerator (employed in transportation, warehousing, and utilities) and denominator (total employed population)
    numerator_vars = ['C24030_010E', 'C24030_037E']  # Male and Female: Transportation, warehousing, and utilities
    denominator_var = 'C24030_001E'  # Total civilian employed population 16 years and over
    # Fetch data for Census Tracts in New York City for the given year (5-year ACS)
    data = c.acs5.state_county_blockgroup(
        numerator_vars + [denominator_var], 
        state_fips=state_fips, 
        county_fips='*',  # All counties in NYC
        blockgroup='*',  # All census tracts in NYC
        year=year
    )
    # Convert to a pandas DataFrame
    df = pd.DataFrame(data)
    df['blockgroupfips'] = df['state'] + df['county'] + df['tract'] + df['block group']
    # Convert GEOID in unit_list to string for proper merging
    unit_list["GEOID"] = unit_list["GEOID"].astype(str)
    # Merge the census data with the Census Tract list
    df1 = pd.merge(df, unit_list, left_on="blockgroupfips", right_on="GEOID", how="right")
    # Convert the variables to numeric types and fill NaNs with 0
    for var in numerator_vars + [denominator_var]:
        df1[var] = pd.to_numeric(df1[var], errors='coerce').fillna(0)
    # Sum the numerator (male and female employed in transportation, warehousing, and utilities)
    df1['numerator'] = df1[numerator_vars].sum(axis=1)
    # Calculate the percentage of employed working in transportation, warehousing, and utilities
    df1['ACS_PCT_TRANSPORT'] = (df1['numerator'] / df1[denominator_var]) * 100
    # Return the final DataFrame with Census Tract FIPS and calculated percentage
    result_df = df1[['blockgroupfips', 'ACS_PCT_TRANSPORT']]
    return result_df

def calculate_pct_retail(api_key, state_fips, unit_list, year):
    # Initialize Census API
    c = Census(api_key)
    # Variables for numerator (employed in retail trade) and denominator (total employed population)
    numerator_vars = ['C24030_009E', 'C24030_036E']  # Male: Retail trade and Female: Retail trade
    denominator_var = 'C24030_001E'  # Total civilian employed population 16 years and over
    # Fetch data for Census Tracts in New York City for the given year (5-year ACS)
    data = c.acs5.state_county_blockgroup(
        numerator_vars + [denominator_var], 
        state_fips=state_fips, 
        county_fips='*',  # All counties in NYC
        blockgroup='*',  # All census tracts in NYC
        year=year
    )
    # Convert to a pandas DataFrame
    df = pd.DataFrame(data)
    df['blockgroupfips'] = df['state'] + df['county'] + df['tract'] + df['block group']
    # Convert GEOID in unit_list to string for proper merging
    unit_list["GEOID"] = unit_list["GEOID"].astype(str)
    # Merge the census data with the Census Tract list
    df1 = pd.merge(df, unit_list, left_on="blockgroupfips", right_on="GEOID", how="right")
    # Convert the variables to numeric types and fill NaNs with 0
    for var in numerator_vars + [denominator_var]:
        df1[var] = pd.to_numeric(df1[var], errors='coerce').fillna(0)
    # Sum the numerator (male and female retail trade workers)
    df1['numerator'] = df1[numerator_vars].sum(axis=1)
    # Calculate the percentage of employed working in retail trade
    df1['ACS_PCT_RETAIL'] = (df1['numerator'] / df1[denominator_var]) * 100
    # Return the final DataFrame with Census Tract FIPS and calculated percentage
    result_df = df1[['blockgroupfips', 'ACS_PCT_RETAIL']]
    return result_df

def calculate_pct_manufact(api_key, state_fips, unit_list, year):
    # Initialize Census API
    c = Census(api_key)
    # Variables for numerator (employed in manufacturing) and denominator (total employed population)
    numerator_vars = ['C24030_007E', 'C24030_034E']  # Male: Manufacturing and Female: Manufacturing
    denominator_var = 'C24030_001E'  # Total civilian employed population 16 years and over
    # Fetch data for Census Tracts in New York City for the given year (5-year ACS)
    data = c.acs5.state_county_blockgroup(
        numerator_vars + [denominator_var], 
        state_fips=state_fips, 
        county_fips='*',  # All counties in NYC
        blockgroup='*',  # All census tracts in NYC
        year=year
    )
    # Convert to a pandas DataFrame
    df = pd.DataFrame(data)
    df['blockgroupfips'] = df['state'] + df['county'] + df['tract'] + df['block group']
    # Convert GEOID in unit_list to string for proper merging
    unit_list["GEOID"] = unit_list["GEOID"].astype(str)
    # Merge the census data with the Census Tract list
    df1 = pd.merge(df, unit_list, left_on="blockgroupfips", right_on="GEOID", how="right")
    # Convert the variables to numeric types and fill NaNs with 0
    for var in numerator_vars + [denominator_var]:
        df1[var] = pd.to_numeric(df1[var], errors='coerce').fillna(0)
    # Sum the numerator (male and female manufacturing workers)
    df1['numerator'] = df1[numerator_vars].sum(axis=1)
    # Calculate the percentage of employed working in manufacturing
    df1['ACS_PCT_MANUFACT'] = (df1['numerator'] / df1[denominator_var]) * 100
    # Return the final DataFrame with Census Tract FIPS and calculated percentage
    result_df = df1[['blockgroupfips', 'ACS_PCT_MANUFACT']]
    return result_df

def calculate_pct_construct(api_key, state_fips, unit_list, year):
    # Initialize Census API
    c = Census(api_key)
    # Variables for numerator (employed in construction) and denominator (total employed population)
    numerator_vars = ['C24030_006E', 'C24030_033E']  # Male: Construction and Female: Construction
    denominator_var = 'C24030_001E'  # Total civilian employed population 16 years and over
    # Fetch data for Census Tracts in New York City for the given year (5-year ACS)
    data = c.acs5.state_county_blockgroup(
        numerator_vars + [denominator_var], 
        state_fips=state_fips, 
        county_fips='*',  # All counties in NYC
        blockgroup='*',  # All census tracts in NYC
        year=year
    )
    # Convert to a pandas DataFrame
    df = pd.DataFrame(data)
    df['blockgroupfips'] = df['state'] + df['county'] + df['tract'] + df['block group']
    # Convert GEOID in unit_list to string for proper merging
    unit_list["GEOID"] = unit_list["GEOID"].astype(str)
    # Merge the census data with the Census Tract list
    df1 = pd.merge(df, unit_list, left_on="blockgroupfips", right_on="GEOID", how="right")
    # Convert the variables to numeric types and fill NaNs with 0
    for var in numerator_vars + [denominator_var]:
        df1[var] = pd.to_numeric(df1[var], errors='coerce').fillna(0)
    # Sum the numerator (male and female construction workers)
    df1['numerator'] = df1[numerator_vars].sum(axis=1)
    # Calculate the percentage of employed working in construction
    df1['ACS_PCT_CONSTRUCT'] = (df1['numerator'] / df1[denominator_var]) * 100
    # Return the final DataFrame with Census Tract FIPS and calculated percentage
    result_df = df1[['blockgroupfips', 'ACS_PCT_CONSTRUCT']]
    return result_df

def calculate_pct_hh_alone_above65(api_key, state_fips, unit_list, year):
    # Initialize Census API
    c = Census(api_key)
    # Variables for numerator (households with one or more people 65+ years) and denominator (total households)
    numerator_var = 'B11007_003E'  # Households with one or more people 65 years and over
    denominator_var = 'B11007_001E'  # Total households
    # Fetch data for Census Tracts in New York City for the given year (5-year ACS)
    data = c.acs5.state_county_blockgroup(
        [numerator_var, denominator_var], 
        state_fips=state_fips, 
        county_fips='*',  # All counties in NYC
        blockgroup='*',  # All census tracts in NYC
        year=year
    )
    # Convert to a pandas DataFrame
    df = pd.DataFrame(data)
    df['blockgroupfips'] = df['state'] + df['county'] + df['tract'] + df['block group']
    unit_list["GEOID"] = unit_list["GEOID"].astype(str)
    # Merge the census data with the Census Tract list
    df1 = pd.merge(df, unit_list, left_on="blockgroupfips", right_on="GEOID", how="right")
    # Convert the variables to numeric types and fill NaNs with 0
    for var in [numerator_var, denominator_var]:
        df1[var] = pd.to_numeric(df1[var], errors='coerce').fillna(0)
    # Calculate the percentage of households with a person 65 years and over living alone
    df1['ACS_PCT_HH_ALONE_ABOVE65'] = (df1[numerator_var] / df1[denominator_var]) * 100
    # Return the final DataFrame with Census Tract FIPS and calculated percentage
    result_df = df1[['blockgroupfips', 'ACS_PCT_HH_ALONE_ABOVE65']]
    return result_df

def calculate_pct_hh_1pers(api_key, state_fips, unit_list, year):
    # Initialize Census API
    c = Census(api_key)
    # Variables for numerator (households with 1 person) and denominator (total households)
    numerator_var = 'B11016_010E'  # 1-person nonfamily households
    denominator_var = 'B11016_001E'  # Total households
    # Fetch data for Census Tracts in New York City for the given year (5-year ACS)
    data = c.acs5.state_county_blockgroup(
        [numerator_var, denominator_var], 
        state_fips=state_fips, 
        county_fips='*',  # All counties in NYC
        blockgroup='*',  # All census tracts in NYC
        year=year
    )
    # Convert to a pandas DataFrame
    df = pd.DataFrame(data)
    df['blockgroupfips'] = df['state'] + df['county'] + df['tract'] + df['block group']
    unit_list["GEOID"] = unit_list["GEOID"].astype(str)
    # Merge the census data with the Census Tract list
    df1 = pd.merge(df, unit_list, left_on="blockgroupfips", right_on="GEOID", how="right")
    # Convert the variables to numeric types and fill NaNs with 0
    for var in [numerator_var, denominator_var]:
        df1[var] = pd.to_numeric(df1[var], errors='coerce').fillna(0)
    # Calculate the percentage of 1-person households
    df1['ACS_PCT_HH_1PERS'] = (df1[numerator_var] / df1[denominator_var]) * 100
    # Return the final DataFrame with Census Tract FIPS and calculated percentage
    result_df = df1[['blockgroupfips', 'ACS_PCT_HH_1PERS']]
    return result_df

def calculate_pct_child_1fam(api_key, state_fips, unit_list, year):
    # Initialize Census API
    c = Census(api_key)
    # Variables for numerator (single-parent families) and denominator (total families with children)
    numerator_vars = ['B09002_009E', 'B09002_015E']  # Single-parent families (female and male householder, no spouse present)
    denominator_var = 'B09002_001E'  # Total children in families
    # Fetch data for Census Tracts in New York City for the given year (5-year ACS)
    data = c.acs5.state_county_blockgroup(
        numerator_vars + [denominator_var], 
        state_fips=state_fips, 
        county_fips='*',  # All counties in NYC
        blockgroup='*',  # All census tracts in NYC
        year=year
    )
    # Convert to a pandas DataFrame
    df = pd.DataFrame(data)
    df['blockgroupfips'] = df['state'] + df['county'] + df['tract'] + df['block group']
    unit_list["GEOID"] = unit_list["GEOID"].astype(str)
    # Merge the census data with the Census Tract list
    df1 = pd.merge(df, unit_list, left_on="blockgroupfips", right_on="GEOID", how="right")
    # Convert the variables to numeric types and fill NaNs with 0
    for var in numerator_vars + [denominator_var]:
        df1[var] = pd.to_numeric(df1[var], errors='coerce').fillna(0)
    # Sum the numerator (single-parent families)
    df1['numerator'] = df1[numerator_vars].sum(axis=1)
    # Calculate the percentage of single-parent families with children
    df1['ACS_PCT_CHILD_1FAM'] = (df1['numerator'] / df1[denominator_var]) * 100
    # Return the final DataFrame with Census Tract FIPS and calculated percentage
    result_df = df1[['blockgroupfips', 'ACS_PCT_CHILD_1FAM']]
    return result_df

def calculate_pct_hh_limit_english(api_key, state_fips, unit_list, year):
    # Initialize Census API
    c = Census(api_key) 
    # Variables for numerator (limited English-speaking households) and denominator (total households)
    numerator_vars = ['C16002_004E', 'C16002_007E', 'C16002_010E', 'C16002_013E']
    denominator_var = 'C16002_001E'
    # Fetch data for Census Tracts in New York City for the given year (5-year ACS)
    data = c.acs5.state_county_blockgroup(
        numerator_vars + [denominator_var], 
        state_fips=state_fips, 
        county_fips='*',  # All counties in NYC
        blockgroup='*',  # All census tracts in NYC
        year=year
    )
    # Convert to a pandas DataFrame
    df = pd.DataFrame(data)
    df['blockgroupfips'] = df['state'] + df['county'] + df['tract'] + df['block group']
    # Load the Census Tract list CSV
    unit_list["GEOID"] = unit_list["GEOID"].astype(str)
    # Merge the census data with the Census Tract list
    df1 = pd.merge(df, unit_list, left_on="blockgroupfips", right_on="GEOID", how="right")
    # Convert the variables to numeric types and fill NaNs with 0
    for var in numerator_vars + [denominator_var]:
        df1[var] = pd.to_numeric(df1[var], errors='coerce').fillna(0)
    # Sum the numerator (limited English-speaking households)
    df1['numerator'] = df1[numerator_vars].sum(axis=1)
    # Calculate the percentage of limited English-speaking households
    df1['ACS_PCT_HH_LIMIT_ENGLISH'] = (df1['numerator'] / df1[denominator_var]) * 100
    # Return the final DataFrame with Census Tract FIPS and calculated percentage
    result_df = df1[['blockgroupfips', 'ACS_PCT_HH_LIMIT_ENGLISH']]
    return result_df

# General function to merge multiple dataframes
def merge_multiple_dataframes(api_key, state_fips, unit_list, year):
    merged_df = None
    
    # Loop through the variable-function mappings
    for var_name, func_name in variable_functions.items():
        print(var_name)
        func = globals()[func_name]  # Get function by name
        temp_df = func(api_key, state_fips, unit_list, year)  # Call the function dynamically
        
        if merged_df is None:
            merged_df = temp_df  # Initialize the merged dataframe
        else:
            merged_df = pd.merge(merged_df, temp_df, on='blockgroupfips')  # Merge on 'tractfips'
    return merged_df

# Usage:
if __name__ == '__main__':
    api_key = ''
    state_fips = ''
    unit_list = pd.read_csv("") #!!!
    year = 2022 #!!!

    # Call the general merge function
    final_df = merge_multiple_dataframes(api_key, state_fips, unit_list, year)
    
    blockgroupfips = final_df['blockgroupfips']
    df_cleaned = final_df.drop(columns=['blockgroupfips'])
    df_cleaned = df_cleaned.where(df_cleaned >= 0, float('nan'))
    df_cleaned['blockgroupfips'] = blockgroupfips
    df_cleaned = df_cleaned[['blockgroupfips'] + [col for col in df_cleaned.columns if col != 'blockgroupfips']]

    # Save the final dataframe to a CSV
    df_cleaned.to_csv('', index=False) #!!!






