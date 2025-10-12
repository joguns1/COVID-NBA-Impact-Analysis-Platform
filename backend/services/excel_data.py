"""
Excel Data Handler for NBA Statistics
Handles loading NBA player and team data from Excel workbooks as fallback when API is unavailable
"""

import os
import pandas as pd
import numpy as np

# Directory for Excel workbooks
EXCEL_DATA_DIR = "data/excel"

def ensure_excel_directory():
    """Ensure the Excel data directory exists"""
    os.makedirs(EXCEL_DATA_DIR, exist_ok=True)
    return EXCEL_DATA_DIR

def get_excel_workbook_path(season):
    """Get the path to the Excel workbook for a specific season"""
    season_year = season.replace("-", "_")
    workbook_name = f"NBA_Stats_{season_year}.xlsx"
    return os.path.join(EXCEL_DATA_DIR, workbook_name)

def load_team_data_from_excel(team_abbr, season):
    """
    Load team data from Excel workbook for a specific season
    Returns DataFrame with team statistics or None if not available
    """
    workbook_path = get_excel_workbook_path(season)
    
    if not os.path.exists(workbook_path):
        print(f"📋 Excel workbook not found: {workbook_path}")
        return None
    
    try:
        # Read the team sheet from the workbook
        team_data = pd.read_excel(workbook_path, sheet_name=team_abbr, engine='openpyxl')
        print(f"📊 Loaded {team_abbr} data from Excel for {season}")
        return team_data
    except Exception as e:
        print(f"⚠️ Failed to load {team_abbr} from Excel {season}: {e}")
        return None

def load_all_seasons_from_excel(team_abbr):
    """
    Load player data for all seasons (2018-2023) from Excel workbooks
    Returns list of dictionaries or empty list if no data available
    """
    seasons = ["2018-19", "2019-20", "2020-21", "2021-22", "2022-23"]
    all_data = []
    
    for season in seasons:
        team_data = load_team_data_from_excel(team_abbr, season)
        if team_data is not None:
            # Add season column
            team_data["SEASON_ID"] = season
            all_data.append(team_data)
    
    if not all_data:
        return []
    
    # Combine all seasons
    combined_data = pd.concat(all_data, ignore_index=True)
    return combined_data.to_dict('records')

def create_sample_excel_workbooks():
    """
    Create sample Excel workbooks with realistic NBA data structure
    This would normally be populated with real NBA data
    """
    ensure_excel_directory()
    seasons = ["2018-19", "2019-20", "2020-21", "2021-22", "2022-23"]
    
    # All 30 NBA teams
    nba_teams = [
        "ATL", "BOS", "BKN", "CHA", "CHI", "CLE", "DAL", "DEN", "DET", "GSW",
        "HOU", "IND", "LAC", "LAL", "MEM", "MIA", "MIL", "MIN", "NOP", "NYK",
        "OKC", "ORL", "PHI", "PHX", "POR", "SAC", "SAS", "TOR", "UTA", "WAS"
    ]
    
    # Sample realistic player data for each team
    team_players = {
        "LAL": ["LeBron James", "Anthony Davis", "Russell Westbrook", "Kyle Kuzma", "Carmelo Anthony", 
                "Dwight Howard", "Rajon Rondo", "Alex Caruso", "Kentavious Caldwell-Pope", "Danny Green"],
        "GSW": ["Stephen Curry", "Klay Thompson", "Draymond Green", "Andrew Wiggins", "Jordan Poole",
                "Kevon Looney", "Gary Payton II", "Otto Porter Jr.", "Nemanja Bjelica", "Juan Toscano-Anderson"],
        "BOS": ["Jayson Tatum", "Jaylen Brown", "Marcus Smart", "Robert Williams", "Al Horford",
                "Grant Williams", "Payton Pritchard", "Romeo Langford", "Josh Richardson", "Dennis Schroder"],
        "ATL": ["Trae Young", "John Collins", "Clint Capela", "Bogdan Bogdanovic", "Kevin Huerter",
                "Danilo Gallinari", "Lou Williams", "Onyeka Okongwu", "De'Andre Hunter", "Cam Reddish"],
        "BKN": ["Kevin Durant", "Kyrie Irving", "James Harden", "Blake Griffin", "DeAndre Jordan",
                "Joe Harris", "Patty Mills", "Nicolas Claxton", "Bruce Brown", "Cam Thomas"],
        "CHA": ["LaMelo Ball", "Terry Rozier", "Gordon Hayward", "Miles Bridges", "Mason Plumlee",
                "Kelly Oubre Jr.", "Cody Martin", "P.J. Washington", "Jalen McDaniels", "Isaiah Thomas"],
        "CHI": ["DeMar DeRozan", "Zach LaVine", "Nikola Vucevic", "Lonzo Ball", "Alex Caruso",
                "Patrick Williams", "Coby White", "Ayo Dosunmu", "Javonte Green", "Matt Thomas"],
        "CLE": ["Darius Garland", "Donovan Mitchell", "Jarrett Allen", "Evan Mobley", "Caris LeVert",
                "Kevin Love", "Ricky Rubio", "Lauri Markkanen", "Collin Sexton", "Dean Wade"],
        "DAL": ["Luka Doncic", "Kristaps Porzingis", "Tim Hardaway Jr.", "Jalen Brunson", "Dorian Finney-Smith",
                "Reggie Bullock", "Dwight Powell", "Maxi Kleber", "Josh Green", "Frank Ntilikina"],
        "DEN": ["Nikola Jokic", "Jamal Murray", "Michael Porter Jr.", "Aaron Gordon", "Monte Morris",
                "Will Barton", "Jeff Green", "Bones Hyland", "Austin Rivers", "JaMychal Green"],
        "DET": ["Cade Cunningham", "Jerami Grant", "Isaiah Stewart", "Killian Hayes", "Saddiq Bey",
                "Kelly Olynyk", "Hamidou Diallo", "Isaiah Livers", "Cory Joseph", "Trey Lyles"],
        "HOU": ["Christian Wood", "Kevin Porter Jr.", "Jalen Green", "Alperen Sengun", "Eric Gordon",
                "Garrison Mathews", "Josh Christopher", "Kenyon Martin Jr.", "Armoni Brooks", "David Nwaba"],
        "IND": ["Domantas Sabonis", "Malcolm Brogdon", "Myles Turner", "Caris LeVert", "T.J. McConnell",
                "Chris Duarte", "Isaiah Jackson", "Buddy Hield", "Justin Holiday", "Torrey Craig"],
        "LAC": ["Paul George", "Kawhi Leonard", "Marcus Morris", "Reggie Jackson", "Nicolas Batum",
                "Ivica Zubac", "Luke Kennard", "Terance Mann", "Amir Coffey", "Isaiah Hartenstein"],
        "MEM": ["Ja Morant", "Jaren Jackson Jr.", "Desmond Bane", "Jonas Valanciunas", "Dillon Brooks",
                "Kyle Anderson", "De'Anthony Melton", "Brandon Clarke", "Steven Adams", "Tyus Jones"],
        "MIA": ["Jimmy Butler", "Bam Adebayo", "Tyler Herro", "Kyle Lowry", "Duncan Robinson",
                "P.J. Tucker", "Gabe Vincent", "Max Strus", "Caleb Martin", "Dewayne Dedmon"],
        "MIL": ["Giannis Antetokounmpo", "Khris Middleton", "Jrue Holiday", "Brook Lopez", "Bobby Portis",
                "Pat Connaughton", "Grayson Allen", "Wesley Matthews", "George Hill", "Donte DiVincenzo"],
        "MIN": ["Karl-Anthony Towns", "Anthony Edwards", "D'Angelo Russell", "Jaden McDaniels", "Malik Beasley",
                "Patrick Beverley", "Jarred Vanderbilt", "Naz Reid", "Taurean Prince", "Jordan McLaughlin"],
        "NOP": ["Zion Williamson", "Brandon Ingram", "CJ McCollum", "Jonas Valanciunas", "Devonte' Graham",
                "Herbert Jones", "Josh Hart", "Jaxson Hayes", "Jose Alvarado", "Larry Nance Jr."],
        "NYK": ["Julius Randle", "RJ Barrett", "Evan Fournier", "Mitchell Robinson", "Derrick Rose",
                "Alec Burks", "Immanuel Quickley", "Obi Toppin", "Quentin Grimes", "Taj Gibson"],
        "OKC": ["Shai Gilgeous-Alexander", "Josh Giddey", "Lu Dort", "Darius Bazley", "Aleksej Pokusevski",
                "Tre Mann", "Jeremiah Robinson-Earl", "Mike Muscala", "Derrick Favors", "Kenrich Williams"],
        "ORL": ["Paolo Banchero", "Franz Wagner", "Wendell Carter Jr.", "Cole Anthony", "Jalen Suggs",
                "Markelle Fultz", "Mo Bamba", "Terrence Ross", "Gary Harris", "Chuma Okeke"],
        "PHI": ["Joel Embiid", "James Harden", "Tyrese Maxey", "Tobias Harris", "P.J. Tucker",
                "De'Anthony Melton", "Montrezl Harrell", "Danuel House Jr.", "Georges Niang", "Shake Milton"],
        "PHX": ["Devin Booker", "Chris Paul", "Deandre Ayton", "Mikal Bridges", "Cameron Johnson",
                "Jae Crowder", "Landry Shamet", "Cameron Payne", "JaVale McGee", "Torrey Craig"],
        "POR": ["Damian Lillard", "Anfernee Simons", "Jusuf Nurkic", "Jerami Grant", "Josh Hart",
                "Nassir Little", "Drew Eubanks", "Trendon Watford", "Shaedon Sharpe", "Gary Payton II"],
        "SAC": ["De'Aaron Fox", "Domantas Sabonis", "Harrison Barnes", "Kevin Huerter", "Keegan Murray",
                "Malik Monk", "Richaun Holmes", "Davion Mitchell", "Terence Davis", "Chimezie Metu"],
        "SAS": ["Dejounte Murray", "Keldon Johnson", "Jakob Poeltl", "Devin Vassell", "Jeremy Sochan",
                "Josh Richardson", "Tre Jones", "Doug McDermott", "Zach Collins", "Malaki Branham"],
        "TOR": ["Pascal Siakam", "Fred VanVleet", "OG Anunoby", "Scottie Barnes", "Gary Trent Jr.",
                "Jakob Poeltl", "Chris Boucher", "Precious Achiuwa", "Thaddeus Young", "Malachi Flynn"],
        "UTA": ["Lauri Markkanen", "Jordan Clarkson", "Mike Conley", "Kelly Olynyk", "Collin Sexton",
                "Walker Kessler", "Malik Beasley", "Jarred Vanderbilt", "Ochai Agbaji", "Talen Horton-Tucker"],
        "WAS": ["Bradley Beal", "Kristaps Porzingis", "Kyle Kuzma", "Monte Morris", "Will Barton",
                "Daniel Gafford", "Deni Avdija", "Corey Kispert", "Rui Hachimura", "Johnny Davis"]
    }
    
    for season in seasons:
        workbook_path = get_excel_workbook_path(season)
        
        if os.path.exists(workbook_path):
            print(f"📋 Excel workbook already exists: {workbook_path}")
            continue
        
        print(f"📝 Creating sample Excel workbook for {season}...")
        
        with pd.ExcelWriter(workbook_path, engine='openpyxl') as writer:
            for team in nba_teams:
                # Get players for this team (use default if not specified)
                players = team_players.get(team, [
                    f"{team} Player 1", f"{team} Player 2", f"{team} Player 3", 
                    f"{team} Player 4", f"{team} Player 5", f"{team} Player 6",
                    f"{team} Player 7", f"{team} Player 8", f"{team} Player 9", f"{team} Player 10"
                ])
                
                # Create realistic player statistics
                team_data = []
                for i, player_name in enumerate(players):
                    # Base stats that vary by player position/role
                    base_pts = 8 + (i * 2)  # 8-26 points range
                    base_reb = 3 + (i * 0.5)  # 3-7.5 rebounds range
                    base_ast = 2 + (i * 0.4)  # 2-5.6 assists range
                    
                    # Add COVID impact based on season
                    covid_multiplier = 1.0
                    if season == "2019-20":
                        covid_multiplier = 0.85  # Shortened season
                    elif season == "2020-21":
                        covid_multiplier = 0.90  # Bubble season
                    elif season == "2021-22":
                        covid_multiplier = 1.05  # Recovery season
                    
                    # Generate statistics with some randomness
                    stats = {
                        "PLAYER_NAME": player_name,
                        "PLAYER_ID": i + 1,
                        "PTS": round(base_pts * covid_multiplier + np.random.normal(0, 2), 1),
                        "REB": round(base_reb * covid_multiplier + np.random.normal(0, 1), 1),
                        "AST": round(base_ast * covid_multiplier + np.random.normal(0, 1), 1),
                        "STL": round(1.2 + np.random.normal(0, 0.3), 1),
                        "BLK": round(0.8 + np.random.normal(0, 0.4), 1),
                        "FG3_PCT": round(0.300 + np.random.normal(0, 0.080), 3),
                        "FG3A": round(4.5 + np.random.normal(0, 2), 1),
                        "FG3M": round(1.4 + np.random.normal(0, 0.8), 1),
                        "SEASON_ID": season
                    }
                    
                    # Ensure realistic minimums
                    stats["PTS"] = max(2.0, stats["PTS"])
                    stats["REB"] = max(1.0, stats["REB"])
                    stats["AST"] = max(0.5, stats["AST"])
                    stats["STL"] = max(0.1, stats["STL"])
                    stats["BLK"] = max(0.0, stats["BLK"])
                    stats["FG3_PCT"] = max(0.100, min(0.500, stats["FG3_PCT"]))
                    stats["FG3A"] = max(0.5, stats["FG3A"])
                    stats["FG3M"] = max(0.0, min(stats["FG3A"], stats["FG3M"]))
                    
                    team_data.append(stats)
                
                # Create DataFrame and save to Excel sheet
                df = pd.DataFrame(team_data)
                df.to_excel(writer, sheet_name=team, index=False)
        
        print(f"✅ Created Excel workbook: {workbook_path}")

def get_excel_data_summary():
    """Get a summary of available Excel data"""
    ensure_excel_directory()
    seasons = ["2018-19", "2019-20", "2020-21", "2021-22", "2022-23"]
    summary = {}
    
    for season in seasons:
        workbook_path = get_excel_workbook_path(season)
        if os.path.exists(workbook_path):
            try:
                # Get sheet names (teams)
                xl_file = pd.ExcelFile(workbook_path, engine='openpyxl')
                teams = xl_file.sheet_names
                summary[season] = {
                    "available": True,
                    "teams": len(teams),
                    "team_list": teams[:5]  # Show first 5 teams
                }
            except Exception as e:
                summary[season] = {"available": False, "error": str(e)}
        else:
            summary[season] = {"available": False, "error": "File not found"}
    
    return summary

if __name__ == "__main__":
    print("🏀 NBA Excel Data Handler")
    print("=" * 50)
    
    # Create sample workbooks
    create_sample_excel_workbooks()
    
    # Show summary
    summary = get_excel_data_summary()
    print("\n📊 Excel Data Summary:")
    for season, info in summary.items():
        if info["available"]:
            print(f"  {season}: ✅ {info['teams']} teams available")
        else:
            print(f"  {season}: ❌ {info['error']}")
