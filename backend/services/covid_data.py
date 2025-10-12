"""
COVID Data Service - Load real COVID data from Excel workbooks
Similar to services/excel_data.py for NBA data
"""
import pandas as pd
import os
import glob

def load_covid_data_from_excel(location=None, season=None):
    """
    Load COVID data from Excel workbooks for a specific location and season
    
    Args:
        location: Country/region name (e.g., 'United States', 'World')
        season: NBA season (e.g., '2019-20', '2020-21')
    
    Returns:
        DataFrame with COVID data or empty DataFrame if not found
    """
    
    if not season:
        print("⚠️ Season parameter required")
        return pd.DataFrame()
    
    # Construct workbook path (COVID files in data/covid directory)
    backend_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    workbook_path = os.path.join(backend_dir, "data", "covid", f"COVID_Data_{season}.xlsx")
    
    if not os.path.exists(workbook_path):
        print(f"❌ COVID workbook not found: {workbook_path}")
        return pd.DataFrame()
    
    try:
        if location:
            # Load specific location sheet
            sheet_name = location.replace(' ', '_').replace('/', '_')[:31]
            
            try:
                df = pd.read_excel(workbook_path, sheet_name=sheet_name)
                print(f"📊 Loaded COVID data for {location} ({season}): {len(df)} records")
                return df
            except ValueError:
                # Sheet not found, try to find similar sheet
                xl_file = pd.ExcelFile(workbook_path)
                available_sheets = xl_file.sheet_names
                
                # Try to find a matching sheet
                for sheet in available_sheets:
                    if location.lower().replace(' ', '_') in sheet.lower():
                        df = pd.read_excel(workbook_path, sheet_name=sheet)
                        print(f"📊 Loaded COVID data for {sheet} (matched {location}, {season}): {len(df)} records")
                        return df
                
                print(f"⚠️ No sheet found for {location} in {season}")
                print(f"   Available sheets: {available_sheets}")
                return pd.DataFrame()
        else:
            # Load all sheets and combine
            xl_file = pd.ExcelFile(workbook_path)
            all_data = []
            
            for sheet_name in xl_file.sheet_names:
                df_sheet = pd.read_excel(workbook_path, sheet_name=sheet_name)
                df_sheet['location'] = sheet_name.replace('_', ' ')
                all_data.append(df_sheet)
            
            if all_data:
                combined_df = pd.concat(all_data, ignore_index=True)
                print(f"📊 Loaded COVID data for all locations ({season}): {len(combined_df)} records")
                return combined_df
            else:
                return pd.DataFrame()
                
    except Exception as e:
        print(f"❌ Error loading COVID data from {workbook_path}: {e}")
        return pd.DataFrame()

def load_all_covid_seasons(location=None):
    """
    Load COVID data across all seasons for a specific location
    
    Args:
        location: Country/region name (e.g., 'United States', 'World')
    
    Returns:
        List of dictionaries containing COVID data records
    """
    
    seasons = ['2018-19', '2019-20', '2020-21', '2021-22', '2022-23']
    all_records = []
    
    for season in seasons:
        df = load_covid_data_from_excel(location, season)
        
        if not df.empty:
            # Convert to records
            records = df.to_dict(orient='records')
            all_records.extend(records)
    
    print(f"📊 Total COVID records loaded for {location or 'all locations'}: {len(all_records)}")
    return all_records

def get_covid_data_summary():
    """Get summary of available COVID data in workbooks"""
    
    covid_dir = "data/covid"
    
    if not os.path.exists(covid_dir):
        return {"error": "COVID data directory not found"}
    
    workbooks = glob.glob(os.path.join(covid_dir, "*.xlsx"))
    
    summary = {
        "total_workbooks": len(workbooks),
        "seasons": [],
        "sample_data": {}
    }
    
    for workbook in workbooks:
        filename = os.path.basename(workbook)
        season = filename.replace("COVID_Data_", "").replace(".xlsx", "")
        summary["seasons"].append(season)
        
        # Get sample data from the first sheet
        try:
            xl_file = pd.ExcelFile(workbook)
            first_sheet = xl_file.sheet_names[0]
            df_sample = pd.read_excel(workbook, sheet_name=first_sheet, nrows=3)
            
            summary["sample_data"][season] = {
                "sample_location": first_sheet,
                "columns": list(df_sample.columns),
                "sample_records": len(df_sample),
                "total_sheets": len(xl_file.sheet_names)
            }
        except Exception as e:
            summary["sample_data"][season] = {"error": str(e)}
    
    return summary

def get_available_covid_locations(season=None):
    """Get list of available locations for COVID data"""
    
    if season:
        workbook_path = f"data/covid/COVID_Data_{season}.xlsx"
        if os.path.exists(workbook_path):
            try:
                xl_file = pd.ExcelFile(workbook_path)
                locations = [sheet.replace('_', ' ') for sheet in xl_file.sheet_names]
                return locations
            except Exception as e:
                print(f"❌ Error reading {workbook_path}: {e}")
                return []
    else:
        # Get locations from all seasons
        all_locations = set()
        covid_dir = "data/covid"
        
        if os.path.exists(covid_dir):
            workbooks = glob.glob(os.path.join(covid_dir, "*.xlsx"))
            
            for workbook in workbooks:
                try:
                    xl_file = pd.ExcelFile(workbook)
                    locations = [sheet.replace('_', ' ') for sheet in xl_file.sheet_names]
                    all_locations.update(locations)
                except Exception as e:
                    continue
        
        return sorted(list(all_locations))

if __name__ == "__main__":
    # Test the COVID data service
    print("🦠 Testing COVID Data Service")
    print("=" * 50)
    
    # Test summary
    summary = get_covid_data_summary()
    print(f"📊 COVID workbooks available: {summary['total_workbooks']}")
    print(f"📅 Seasons: {summary['seasons']}")
    
    # Test loading specific data
    us_data = load_covid_data_from_excel('United States', '2020-21')
    print(f"🇺🇸 US 2020-21 data: {len(us_data)} records")
    
    if not us_data.empty:
        print(f"📋 Sample US data:")
        print(us_data.head(3).to_string(index=False))
    
    # Test available locations
    locations = get_available_covid_locations('2020-21')
    print(f"🌍 Available locations for 2020-21: {locations}")
    
    print("\n✅ COVID data service test complete!")
