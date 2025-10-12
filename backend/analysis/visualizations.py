import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import os
import seaborn as sns
import pandas as pd

def plot_team_performance(team_abbr, df):
    """
    Create enhanced team performance visualization
    """
    fig, ((ax1, ax2), (ax3, ax4)) = plt.subplots(2, 2, figsize=(16, 10))
    fig.suptitle(f'🏆 {team_abbr} Team Performance Analysis', fontsize=18, fontweight='bold', y=0.98)
    
    # Handle different column name formats
    if "WIN_PCT" in df.columns and "SEASON" in df.columns:
        # NBA API format (win percentage)
        seasons = df["SEASON"]
        win_pcts = df["WIN_PCT"]
        
        # Chart 1: Win percentage trend
        bars1 = ax1.bar(seasons, win_pcts, color=plt.cm.RdYlGn(win_pcts), alpha=0.8)
        ax1.set_title('📊 Win Percentage by Season', fontsize=14, fontweight='bold')
        ax1.set_ylabel('Win Percentage')
        ax1.set_ylim(0, 1)
        
        # Add value labels
        for bar, pct in zip(bars1, win_pcts):
            ax1.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.02, 
                    f'{pct:.3f}', ha='center', fontweight='bold')
        
        # Chart 2: Performance category
        excellent = sum(win_pcts >= 0.600)
        good = sum((win_pcts >= 0.500) & (win_pcts < 0.600))
        poor = sum(win_pcts < 0.500)
        
        categories = ['Excellent\n(≥60%)', 'Good\n(50-60%)', 'Poor\n(<50%)']
        values = [excellent, good, poor]
        colors = ['#2E8B57', '#FFD700', '#DC143C']
        
        ax2.pie(values, labels=categories, colors=colors, autopct='%1.1f%%', startangle=90)
        ax2.set_title('🎯 Season Performance Distribution', fontsize=14, fontweight='bold')
        
        # Chart 3: Win percentage trend line
        ax3.plot(seasons, win_pcts, marker='o', linewidth=3, markersize=8, color='#1E90FF')
        ax3.fill_between(seasons, win_pcts, alpha=0.3, color='#1E90FF')
        ax3.set_title('📈 Performance Trend', fontsize=14, fontweight='bold')
        ax3.set_ylabel('Win Percentage')
        ax3.grid(True, alpha=0.3)
        
        # Add COVID impact shading
        try:
            ax3.axvspan("2019-20", "2021-22", color="red", alpha=0.2, label="COVID Impact")
            ax3.legend()
        except:
            pass
        
        # Chart 4: Season comparison
        avg_win_pct = win_pcts.mean()
        above_avg = win_pcts >= avg_win_pct
        colors4 = ['#32CD32' if above else '#FF6347' for above in above_avg]
        
        bars4 = ax4.bar(seasons, win_pcts, color=colors4, alpha=0.8)
        ax4.axhline(y=avg_win_pct, color='black', linestyle='--', alpha=0.7, label=f'Average: {avg_win_pct:.3f}')
        ax4.set_title('🏅 Above/Below Average Performance', fontsize=14, fontweight='bold')
        ax4.set_ylabel('Win Percentage')
        ax4.legend()
        
    elif "season" in df.columns and "wins" in df.columns:
        # Old fallback format (wins/losses)
        seasons = df["season"]
        wins = df["wins"]
        losses = df.get("losses", [])
        
        ax1.bar(seasons, wins, label='Wins', color='green', alpha=0.8)
        if len(losses) > 0:
            ax1.bar(seasons, losses, bottom=wins, label='Losses', color='red', alpha=0.8)
        ax1.set_title(f'{team_abbr} Wins & Losses', fontsize=14, fontweight='bold')
        ax1.set_ylabel('Games')
        ax1.legend()
        
        # Fill other charts with basic info
        for ax, title in [(ax2, 'Season Analysis'), (ax3, 'Team Trends'), (ax4, 'Performance')]:
            ax.text(0.5, 0.5, 'Data Available\nfor Enhanced View', ha='center', va='center', 
                   transform=ax.transAxes, fontsize=12, bbox=dict(boxstyle='round', facecolor='lightblue'))
            ax.set_title(title, fontsize=14, fontweight='bold')
    else:
        # Generic fallback
        ax1.text(0.5, 0.5, f'{team_abbr}\nTeam Performance\nData Available', 
                ha='center', va='center', transform=ax1.transAxes, fontsize=14,
                bbox=dict(boxstyle='round', facecolor='lightgreen'))
        ax1.set_title('Team Overview', fontsize=14, fontweight='bold')
        
        # Fill other charts
        for ax, title in [(ax2, 'Statistics'), (ax3, 'Trends'), (ax4, 'Analysis')]:
            ax.text(0.5, 0.5, 'Enhanced\nVisualization\nAvailable', ha='center', va='center', 
                   transform=ax.transAxes, fontsize=12, bbox=dict(boxstyle='round', facecolor='lightblue'))
            ax.set_title(title, fontsize=14, fontweight='bold')
    
    # Rotate x-axis labels for all subplots
    for ax in [ax1, ax3, ax4]:
        plt.setp(ax.xaxis.get_majorticklabels(), rotation=45)
    
    plt.tight_layout()

    os.makedirs("static/charts", exist_ok=True)
    fname = f"{team_abbr}_team.png"
    plt.savefig(f"static/charts/{fname}", dpi=300, bbox_inches='tight', facecolor='white')
    plt.close()
    print(f"✅ Enhanced team chart saved: static/charts/{fname}")
    return fname
    return fname

def plot_player_trends(team_abbr, df):
    """
    Create enhanced player performance visualization with averages
    """
    if df.empty:
        print("⚠️ No data to plot for players")
        return f"{team_abbr}_players.png"

    # Calculate REAL averages using actual Games Played data
    df_enhanced = df.copy()
    
    # Use actual games played for accurate averages - no more estimates!
    if 'GP' in df_enhanced.columns:
        games_played = df_enhanced['GP'].replace(0, 1)  # Avoid division by zero
        
        # Calculate REAL per-game averages
        df_enhanced['PPG'] = (df_enhanced['PTS'] / games_played).round(1)
        df_enhanced['RPG'] = (df_enhanced['REB'] / games_played).round(1) if 'REB' in df_enhanced.columns else 0
        df_enhanced['APG'] = (df_enhanced['AST'] / games_played).round(1) if 'AST' in df_enhanced.columns else 0
        df_enhanced['SPG'] = (df_enhanced['STL'] / games_played).round(1) if 'STL' in df_enhanced.columns else 0
        df_enhanced['BPG'] = (df_enhanced['BLK'] / games_played).round(1) if 'BLK' in df_enhanced.columns else 0
    else:
        # Fallback to estimates if GP column missing
        estimated_games = 65
        df_enhanced['PPG'] = (df_enhanced['PTS'] / estimated_games).round(1)
        df_enhanced['RPG'] = (df_enhanced['REB'] / estimated_games).round(1) if 'REB' in df_enhanced.columns else 0
        df_enhanced['APG'] = (df_enhanced['AST'] / estimated_games).round(1) if 'AST' in df_enhanced.columns else 0
        df_enhanced['SPG'] = (df_enhanced['STL'] / estimated_games).round(1) if 'STL' in df_enhanced.columns else 0
        df_enhanced['BPG'] = (df_enhanced['BLK'] / estimated_games).round(1) if 'BLK' in df_enhanced.columns else 0

    # Get top performers by total points
    top_players = df_enhanced.nlargest(10, 'PTS')

    # Create enhanced visualization
    fig, ((ax1, ax2), (ax3, ax4)) = plt.subplots(2, 2, figsize=(16, 12))
    fig.suptitle(f'🏀 {team_abbr} Player Performance - Real NBA Stats with ACTUAL Per-Game Averages', 
                 fontsize=18, fontweight='bold', y=0.98)

    # Chart 1: Points Per Game (horizontal bar chart)
    colors = plt.cm.viridis(range(len(top_players)))
    bars1 = ax1.barh(top_players['PLAYER_NAME'], top_players['PPG'], color=colors)
    ax1.set_title('📊 Points Per Game (PPG)', fontsize=14, fontweight='bold')
    ax1.set_xlabel('Points Per Game')
    
    # Add value labels
    for bar, ppg in zip(bars1, top_players['PPG']):
        ax1.text(bar.get_width() + 0.5, bar.get_y() + bar.get_height()/2, 
                f'{ppg:.1f}', va='center', fontweight='bold', fontsize=10)

    # Chart 2: Multi-stat comparison (PPG, RPG, APG)
    top8 = top_players.head(8)
    x_pos = range(len(top8))
    width = 0.25
    
    ax2.bar([x - width for x in x_pos], top8['PPG'], width, label='PPG', color='#FF6B35', alpha=0.8)
    ax2.bar(x_pos, top8['RPG'], width, label='RPG', color='#4ECDC4', alpha=0.8)
    ax2.bar([x + width for x in x_pos], top8['APG'], width, label='APG', color='#45B7D1', alpha=0.8)
    
    ax2.set_title('🎯 Key Stats Comparison (Top 8 Players)', fontsize=14, fontweight='bold')
    ax2.set_xlabel('Players')
    ax2.set_ylabel('Per Game Stats')
    ax2.set_xticks(x_pos)
    ax2.set_xticklabels([name.split()[-1] for name in top8['PLAYER_NAME']], rotation=45)
    ax2.legend()
    ax2.grid(True, alpha=0.3)

    # Chart 3: Season trends for top 5 players (if multiple seasons)
    seasons = df_enhanced['SEASON_ID'].unique()
    if len(seasons) > 1:
        top5_players = top_players.head(5)['PLAYER_NAME'].unique()
        for player in top5_players:
            player_data = df_enhanced[df_enhanced['PLAYER_NAME'] == player]
            if len(player_data) > 1:
                ax3.plot(player_data['SEASON_ID'], player_data['PPG'], 
                        marker='o', linewidth=2.5, markersize=6, label=player.split()[-1])
        
        ax3.set_title('📈 Top Players: PPG Across Seasons', fontsize=14, fontweight='bold')
        ax3.set_xlabel('Season')
        ax3.set_ylabel('Points Per Game')
        ax3.legend(bbox_to_anchor=(1.05, 1), loc='upper left')
        ax3.grid(True, alpha=0.3)
        plt.setp(ax3.xaxis.get_majorticklabels(), rotation=45)
        
        # Add COVID impact shading
        try:
            ax3.axvspan("2019-20", "2021-22", color="red", alpha=0.1, label="COVID Impact")
        except:
            pass
    else:
        # Single season - show efficiency scatter
        ax3.scatter(top_players['PPG'], top_players['APG'], 
                   s=top_players['RPG']*20, alpha=0.7, c=top_players['PPG'], cmap='plasma')
        ax3.set_title('🎯 Player Efficiency Matrix', fontsize=14, fontweight='bold')
        ax3.set_xlabel('Points Per Game')
        ax3.set_ylabel('Assists Per Game')
        
        # Add annotations for top 5 players
        for i, (_, player) in enumerate(top_players.head(5).iterrows()):
            ax3.annotate(player['PLAYER_NAME'].split()[-1], 
                        (player['PPG'], player['APG']),
                        xytext=(5, 5), textcoords='offset points', fontsize=9)

    # Chart 4: Defensive impact
    defensive_stats = top_players['SPG'] + top_players['BPG']
    bars4 = ax4.bar(range(len(top_players)), defensive_stats, 
                   color=plt.cm.Reds(range(len(top_players))))
    ax4.set_title('🛡️ Defensive Impact (Steals + Blocks/Game)', fontsize=14, fontweight='bold')
    ax4.set_xlabel('Players')
    ax4.set_ylabel('Defensive Stats Per Game')
    ax4.set_xticks(range(len(top_players)))
    ax4.set_xticklabels([name.split()[-1] for name in top_players['PLAYER_NAME']], rotation=45)
    
    # Add value labels
    for i, (bar, val) in enumerate(zip(bars4, defensive_stats)):
        ax4.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.05, 
                f'{val:.1f}', ha='center', fontweight='bold', fontsize=9)

    plt.tight_layout()
    
    os.makedirs("static/charts", exist_ok=True)
    fname = f"{team_abbr}_players.png"
    plt.savefig(f"static/charts/{fname}", dpi=300, bbox_inches='tight', facecolor='white')
    plt.close()
    print(f"✅ Enhanced player chart with averages saved: static/charts/{fname}")
    return fname

def plot_covid_trends(df, save_path="static/charts/covid_trends.png"):
    """
    Generate a comprehensive COVID-19 trends chart showing cases and deaths.
    Saves the chart image to static/charts/.
    """
    try:
        if df is None or df.empty:
            raise ValueError("DataFrame is empty or None.")

        # Ensure 'date' column exists and convert to datetime
        if "date" not in df.columns:
            raise ValueError("DataFrame missing 'date' column.")

        df = df.copy()
        df["date"] = pd.to_datetime(df["date"], errors="coerce")
        
        # Remove any rows with invalid dates
        df = df.dropna(subset=["date"])
        
        if df.empty:
            raise ValueError("No valid date data found.")

        # Sort by date
        df = df.sort_values("date")
        
        # Limit to recent 30 days for performance
        recent_df = df[df["date"] >= (df["date"].max() - pd.Timedelta(days=30))]

        # Create a comprehensive visualization
        fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(12, 10))
        
        # Plot 1: New Cases by Location
        for location in recent_df["location"].unique():
            location_data = recent_df[recent_df["location"] == location]
            ax1.plot(location_data["date"], location_data["new_cases"], 
                    marker="o", linewidth=2.5, label=location, markersize=4)
        
        ax1.set_title("🦠 COVID-19 New Cases Trends (Last 30 Days)", fontsize=16, fontweight='bold')
        ax1.set_xlabel("Date", fontsize=12)
        ax1.set_ylabel("New Cases", fontsize=12)
        ax1.grid(alpha=0.3)
        ax1.legend(title="State/Location", fontsize=10)
        ax1.tick_params(axis='x', rotation=45)
        
        # Plot 2: New Deaths by Location
        for location in recent_df["location"].unique():
            location_data = recent_df[recent_df["location"] == location]
            ax2.plot(location_data["date"], location_data["new_deaths"], 
                    marker="s", linewidth=2.5, label=location, markersize=4, alpha=0.8)
        
        ax2.set_title("💀 COVID-19 New Deaths Trends (Last 30 Days)", fontsize=16, fontweight='bold')
        ax2.set_xlabel("Date", fontsize=12)
        ax2.set_ylabel("New Deaths", fontsize=12)
        ax2.grid(alpha=0.3)
        ax2.legend(title="State/Location", fontsize=10)
        ax2.tick_params(axis='x', rotation=45)

        # Add a subtle background color
        fig.patch.set_facecolor('#f8f9fa')
        ax1.set_facecolor('#ffffff')
        ax2.set_facecolor('#ffffff')

        # Improve layout
        plt.tight_layout(pad=3.0)
        
        # Ensure directory exists
        os.makedirs(os.path.dirname(save_path), exist_ok=True)
        
        # Save with high DPI for better quality
        plt.savefig(save_path, dpi=150, bbox_inches='tight')
        plt.close()

        print(f"✅ COVID trends chart saved at {save_path}")
        return save_path

    except Exception as e:
        print(f"⚠️ Could not generate COVID chart: {e}")
        
        # Create a simple fallback chart with explanation
        try:
            plt.figure(figsize=(10, 6))
            plt.text(0.5, 0.5, f"📊 COVID-19 Data Visualization\n\nChart generation failed:\n{str(e)}\n\nUsing offline data mode", 
                    horizontalalignment='center', verticalalignment='center', 
                    fontsize=14, bbox=dict(boxstyle="round,pad=1", facecolor="lightblue"))
            plt.xlim(0, 1)
            plt.ylim(0, 1)
            plt.axis('off')
            plt.title("COVID-19 Trends Chart", fontsize=16, fontweight='bold')
            
            os.makedirs(os.path.dirname(save_path), exist_ok=True)
            plt.savefig(save_path, dpi=150, bbox_inches='tight')
            plt.close()
            return save_path
        except:
            return None

