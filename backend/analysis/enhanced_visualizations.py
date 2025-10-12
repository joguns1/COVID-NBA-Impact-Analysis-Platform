"""
Enhanced NBA Data Visualizations
Creates visually appealing charts for real NBA player statistics and averages
"""

import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
import numpy as np
import os

# matplotlib and seaborn chart setup
plt.style.use('default')
sns.set_palette("husl")
plt.rcParams['figure.figsize'] = [12, 8]
plt.rcParams['font.size'] = 11
plt.rcParams['axes.grid'] = True
plt.rcParams['grid.alpha'] = 0.3

def create_player_averages_chart(team_data, team_abbr, output_path):
    """
    Create an enhanced visualization showing player averages (PPG, RPG, APG)
    """
    if team_data.empty:
        print(f"⚠️ No data available for {team_abbr}")
        return
    
    # Filter to top players by total points and ensure we have averages
    if 'PPG' not in team_data.columns:
        print(f"⚠️ No averages data for {team_abbr}")
        return
    
    # Get top 10 players by total points across all seasons
    top_players = team_data.nlargest(10, 'PTS').copy()
    
    # Create subplots
    fig, ((ax1, ax2), (ax3, ax4)) = plt.subplots(2, 2, figsize=(16, 12))
    fig.suptitle(f'🏀 {team_abbr} Player Performance Analysis - Real NBA Stats', 
                 fontsize=20, fontweight='bold', y=0.98)
    
    # Chart 1: Points Per Game (Horizontal Bar Chart)
    colors1 = sns.color_palette("viridis", len(top_players))
    bars1 = ax1.barh(top_players['PLAYER_NAME'], top_players['PPG'], color=colors1)
    ax1.set_title('📊 Points Per Game (PPG)', fontsize=14, fontweight='bold')
    ax1.set_xlabel('Points Per Game')
    
    # Add value labels on bars
    for i, (bar, ppg) in enumerate(zip(bars1, top_players['PPG'])):
        ax1.text(bar.get_width() + 0.5, bar.get_y() + bar.get_height()/2, 
                f'{ppg:.1f}', va='center', fontweight='bold')
    
    # Chart 2: Rebounds + Assists Per Game (Stacked Bar)
    x_pos = np.arange(len(top_players))
    bars2a = ax2.bar(x_pos, top_players['RPG'], label='Rebounds/Game', 
                     color=sns.color_palette("Blues_r", 1)[0], alpha=0.8)
    bars2b = ax2.bar(x_pos, top_players['APG'], bottom=top_players['RPG'], 
                     label='Assists/Game', color=sns.color_palette("Oranges_r", 1)[0], alpha=0.8)
    
    ax2.set_title('🎯 Rebounds + Assists Per Game', fontsize=14, fontweight='bold')
    ax2.set_xlabel('Players')
    ax2.set_ylabel('Per Game Stats')
    ax2.set_xticks(x_pos)
    ax2.set_xticklabels([name.split()[-1] for name in top_players['PLAYER_NAME']], rotation=45)
    ax2.legend()
    
    # Chart 3: Multi-Season Performance (if multiple seasons)
    seasons = top_players['SEASON_ID'].unique()
    if len(seasons) > 1:
        # Show top 5 players across seasons
        top_5_players = top_players.groupby('PLAYER_NAME')['PPG'].mean().nlargest(5).index
        season_data = team_data[team_data['PLAYER_NAME'].isin(top_5_players)]
        
        for player in top_5_players:
            player_seasons = season_data[season_data['PLAYER_NAME'] == player]
            ax3.plot(player_seasons['SEASON_ID'], player_seasons['PPG'], 
                    marker='o', linewidth=2.5, markersize=8, label=player.split()[-1])
        
        ax3.set_title('📈 Top Players: PPG Across Seasons', fontsize=14, fontweight='bold')
        ax3.set_xlabel('Season')
        ax3.set_ylabel('Points Per Game')
        ax3.legend(bbox_to_anchor=(1.05, 1), loc='upper left')
        ax3.grid(True, alpha=0.3)
        plt.setp(ax3.xaxis.get_majorticklabels(), rotation=45)
    else:
        # Single season - show shooting efficiency
        if 'FG3_PCT' in top_players.columns:
            scatter = ax3.scatter(top_players['FG3A'], top_players['FG3_PCT'], 
                                s=top_players['PPG']*10, alpha=0.7, 
                                c=top_players['PPG'], cmap='viridis')
            ax3.set_title('🎯 3-Point Shooting Efficiency', fontsize=14, fontweight='bold')
            ax3.set_xlabel('3-Point Attempts Per Game')
            ax3.set_ylabel('3-Point Percentage')
            
            # Add colorbar
            cbar = plt.colorbar(scatter, ax=ax3)
            cbar.set_label('Points Per Game')
            
            # Add player name annotations
            for i, name in enumerate(top_players['PLAYER_NAME']):
                if i < 5:  # Only label top 5 to avoid clutter
                    ax3.annotate(name.split()[-1], 
                               (top_players.iloc[i]['FG3A'], top_players.iloc[i]['FG3_PCT']),
                               xytext=(5, 5), textcoords='offset points', fontsize=9)
    
    # Chart 4: Player Role Distribution (Pie Chart of Playing Time)
    if 'MPG' in top_players.columns:
        # Group players by playing time ranges
        playing_time_ranges = []
        labels = []
        
        for _, player in top_players.iterrows():
            mpg = player['MPG']
            if mpg >= 30:
                playing_time_ranges.append('Star Players (30+ min)')
            elif mpg >= 20:
                playing_time_ranges.append('Starters (20-30 min)')
            elif mpg >= 10:
                playing_time_ranges.append('Role Players (10-20 min)')
            else:
                playing_time_ranges.append('Bench Players (<10 min)')
        
        role_counts = pd.Series(playing_time_ranges).value_counts()
        colors4 = sns.color_palette("Set3", len(role_counts))
        
        wedges, texts, autotexts = ax4.pie(role_counts.values, labels=role_counts.index, 
                                          autopct='%1.1f%%', colors=colors4, startangle=90)
        ax4.set_title('⏱️ Player Roles by Minutes', fontsize=14, fontweight='bold')

        for autotext in autotexts:
            autotext.set_color('white')
            autotext.set_fontweight('bold')
    else:
        # Fallback: Show steals + blocks
        defensive_stats = top_players['SPG'] + top_players['BPG']
        bars4 = ax4.bar(range(len(top_players)), defensive_stats, 
                       color=sns.color_palette("Reds_r", len(top_players)))
        ax4.set_title('🛡️ Defensive Impact (Steals + Blocks)', fontsize=14, fontweight='bold')
        ax4.set_xlabel('Players')
        ax4.set_ylabel('Steals + Blocks Per Game')
        ax4.set_xticks(range(len(top_players)))
        ax4.set_xticklabels([name.split()[-1] for name in top_players['PLAYER_NAME']], rotation=45)
    
    plt.tight_layout()
    plt.savefig(output_path, dpi=300, bbox_inches='tight', facecolor='white')
    plt.close()
    print(f"✅ Enhanced chart saved: {output_path}")

def create_team_comparison_chart(team_data, team_abbr, output_path):
    """
    Create a comprehensive team performance comparison across seasons
    """
    if team_data.empty:
        return
    
    fig, ((ax1, ax2), (ax3, ax4)) = plt.subplots(2, 2, figsize=(16, 12))
    fig.suptitle(f'🏆 {team_abbr} Team Performance Analysis Across Seasons', 
                 fontsize=20, fontweight='bold', y=0.98)
    
    # Group by season for team-level analysis
    season_stats = team_data.groupby('SEASON_ID').agg({
        'PPG': 'mean',
        'RPG': 'mean', 
        'APG': 'mean',
        'SPG': 'mean',
        'BPG': 'mean',
        'PLAYER_NAME': 'count'
    }).round(1)
    
    season_stats.rename(columns={'PLAYER_NAME': 'ROSTER_SIZE'}, inplace=True)
    
    if len(season_stats) > 1:
        # Chart 1: Team scoring trends
        ax1.plot(season_stats.index, season_stats['PPG'], marker='o', linewidth=3, 
                markersize=8, color='#FF6B35', label='Points Per Game')
        ax1.set_title('📈 Team Scoring Trends', fontsize=14, fontweight='bold')
        ax1.set_xlabel('Season')
        ax1.set_ylabel('Average Points Per Game')
        ax1.grid(True, alpha=0.3)
        plt.setp(ax1.xaxis.get_majorticklabels(), rotation=45)
        
        # Highlight COVID seasons
        covid_seasons = ['2019-20', '2020-21']
        for season in covid_seasons:
            if season in season_stats.index:
                ax1.axvline(x=season, color='red', linestyle='--', alpha=0.7, label=f'COVID: {season}')
        ax1.legend()
        
        # Chart 2: Balanced performance radar
        categories = ['PPG', 'RPG', 'APG', 'SPG', 'BPG']
        latest_season = season_stats.index[-1]
        values = [season_stats.loc[latest_season, cat] for cat in categories]
        
        # Normalize values for radar chart (scale 0-10)
        max_vals = [30, 15, 10, 3, 2]  # Reasonable maximums for each stat
        normalized_values = [min(10, (val/max_val)*10) for val, max_val in zip(values, max_vals)]
        
        angles = np.linspace(0, 2*np.pi, len(categories), endpoint=False).tolist()
        normalized_values += normalized_values[:1]  # Complete the circle
        angles += angles[:1]
        
        ax2.plot(angles, normalized_values, 'o-', linewidth=2, color='#4ECDC4')
        ax2.fill(angles, normalized_values, alpha=0.25, color='#4ECDC4')
        ax2.set_xticks(angles[:-1])
        ax2.set_xticklabels(categories)
        ax2.set_title(f'🎯 Team Balance ({latest_season})', fontsize=14, fontweight='bold')
        ax2.set_ylim(0, 10)
        ax2.grid(True)
        
        # Chart 3: Season-over-season changes
        if len(season_stats) >= 2:
            changes = season_stats.diff().dropna()
            seasons = changes.index
            
            x_pos = np.arange(len(seasons))
            width = 0.15
            
            ax3.bar(x_pos - 2*width, changes['PPG'], width, label='PPG Change', alpha=0.8)
            ax3.bar(x_pos - width, changes['RPG'], width, label='RPG Change', alpha=0.8)
            ax3.bar(x_pos, changes['APG'], width, label='APG Change', alpha=0.8)
            ax3.bar(x_pos + width, changes['SPG'], width, label='SPG Change', alpha=0.8)
            ax3.bar(x_pos + 2*width, changes['BPG'], width, label='BPG Change', alpha=0.8)
            
            ax3.set_title('📊 Year-over-Year Changes', fontsize=14, fontweight='bold')
            ax3.set_xlabel('Season')
            ax3.set_ylabel('Change from Previous Season')
            ax3.set_xticks(x_pos)
            ax3.set_xticklabels(seasons, rotation=45)
            ax3.legend(bbox_to_anchor=(1.05, 1), loc='upper left')
            ax3.axhline(y=0, color='black', linestyle='-', alpha=0.3)
        
        # Chart 4: Roster depth analysis
        ax4.bar(season_stats.index, season_stats['ROSTER_SIZE'], 
               color=sns.color_palette("viridis", len(season_stats)))
        ax4.set_title('👥 Roster Size by Season', fontsize=14, fontweight='bold')
        ax4.set_xlabel('Season')
        ax4.set_ylabel('Number of Players')
        plt.setp(ax4.xaxis.get_majorticklabels(), rotation=45)
        
        # Add value labels on bars
        for i, (season, size) in enumerate(zip(season_stats.index, season_stats['ROSTER_SIZE'])):
            ax4.text(i, size + 0.5, str(int(size)), ha='center', fontweight='bold')
    
    else:
        # Single season - show individual player contributions
        top_players = team_data.nlargest(8, 'PPG')
        
        # Chart 1: Player contributions
        ax1.barh(top_players['PLAYER_NAME'], top_players['PPG'], 
                color=sns.color_palette("viridis", len(top_players)))
        ax1.set_title('🌟 Top Scorers', fontsize=14, fontweight='bold')
        ax1.set_xlabel('Points Per Game')
        
        # Charts 2-4: Other player stats
        for ax, stat, title in [(ax2, 'RPG', '🏀 Top Rebounders'), 
                               (ax3, 'APG', '🎯 Top Passers'),
                               (ax4, 'SPG', '🛡️ Top Defenders')]:
            top_stat = team_data.nlargest(5, stat)
            ax.bar(range(len(top_stat)), top_stat[stat], 
                  color=sns.color_palette("husl", len(top_stat)))
            ax.set_title(title, fontsize=14, fontweight='bold')
            ax.set_xticks(range(len(top_stat)))
            ax.set_xticklabels([name.split()[-1] for name in top_stat['PLAYER_NAME']], rotation=45)
    
    plt.tight_layout()
    plt.savefig(output_path, dpi=300, bbox_inches='tight', facecolor='white')
    plt.close()
    print(f"✅ Team comparison chart saved: {output_path}")

def create_covid_impact_visualization(team_data, team_abbr, output_path):
    """
    Create visualization specifically showing COVID impact on team performance
    """
    if team_data.empty:
        return
    
    fig, ((ax1, ax2), (ax3, ax4)) = plt.subplots(2, 2, figsize=(16, 12))
    fig.suptitle(f'🦠 COVID-19 Impact on {team_abbr} Performance (2018-2023)', 
                 fontsize=20, fontweight='bold', y=0.98)
    
    # Group by season
    season_stats = team_data.groupby('SEASON_ID').agg({
        'PPG': 'mean',
        'RPG': 'mean',
        'APG': 'mean',
        'MPG': 'mean'
    }).round(1)
    
    if len(season_stats) >= 3:
        # Chart 1: COVID impact timeline
        seasons = season_stats.index
        colors = ['#2E8B57' if '2018' in s or '2022' in s or '2023' in s 
                 else '#FF4500' for s in seasons]
        
        bars = ax1.bar(seasons, season_stats['PPG'], color=colors, alpha=0.8)
        ax1.set_title('📊 Scoring Impact: Pre-COVID vs COVID vs Recovery', fontsize=14, fontweight='bold')
        ax1.set_ylabel('Average Points Per Game')
        plt.setp(ax1.xaxis.get_majorticklabels(), rotation=45)
        
        # Add value labels
        for bar, ppg in zip(bars, season_stats['PPG']):
            ax1.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.2, 
                    f'{ppg:.1f}', ha='center', fontweight='bold')
        
        # Add legend
        ax1.text(0.02, 0.95, '🟢 Normal Seasons\n🟠 COVID Affected', 
                transform=ax1.transAxes, verticalalignment='top',
                bbox=dict(boxstyle='round', facecolor='white', alpha=0.8))
        
        # Chart 2: Multi-stat COVID comparison
        pre_covid = season_stats.loc[season_stats.index < '2020'].mean()
        covid_era = season_stats.loc[(season_stats.index >= '2019-20') & (season_stats.index <= '2021-22')].mean()
        post_covid = season_stats.loc[season_stats.index >= '2022'].mean() if any(s >= '2022' for s in season_stats.index) else covid_era
        
        stats = ['PPG', 'RPG', 'APG']
        x_pos = np.arange(len(stats))
        width = 0.25
        
        ax2.bar(x_pos - width, [pre_covid[s] for s in stats], width, 
               label='Pre-COVID (2018-19)', color='#2E8B57', alpha=0.8)
        ax2.bar(x_pos, [covid_era[s] for s in stats], width, 
               label='COVID Era (2019-22)', color='#FF4500', alpha=0.8)
        ax2.bar(x_pos + width, [post_covid[s] for s in stats], width, 
               label='Recovery (2022+)', color='#4169E1', alpha=0.8)
        
        ax2.set_title('📈 Statistical Comparison by Era', fontsize=14, fontweight='bold')
        ax2.set_xlabel('Statistics')
        ax2.set_ylabel('Average Per Game')
        ax2.set_xticks(x_pos)
        ax2.set_xticklabels(stats)
        ax2.legend()
        
        # Chart 3: Recovery trajectory
        if len(season_stats) >= 4:
            recovery_seasons = ['2020-21', '2021-22', '2022-23']
            recovery_data = season_stats.loc[season_stats.index.isin(recovery_seasons)]
            
            if len(recovery_data) >= 2:
                ax3.plot(recovery_data.index, recovery_data['PPG'], 'o-', 
                        linewidth=3, markersize=8, color='#32CD32', label='Scoring Recovery')
                ax3.plot(recovery_data.index, recovery_data['APG'], 's-', 
                        linewidth=3, markersize=8, color='#1E90FF', label='Assists Recovery')
                
                ax3.set_title('🔄 Recovery Trajectory', fontsize=14, fontweight='bold')
                ax3.set_ylabel('Per Game Stats')
                ax3.legend()
                ax3.grid(True, alpha=0.3)
                plt.setp(ax3.xaxis.get_majorticklabels(), rotation=45)
        
        # Chart 4: Player minutes impact
        if 'MPG' in season_stats.columns:
            ax4.bar(season_stats.index, season_stats['MPG'], 
                   color=['#FF6B6B' if 'COVID' in str(s) or '2020' in str(s) or '2021' in str(s) 
                         else '#4ECDC4' for s in season_stats.index])
            ax4.set_title('⏱️ Playing Time Impact', fontsize=14, fontweight='bold')
            ax4.set_ylabel('Average Minutes Per Game')
            plt.setp(ax4.xaxis.get_majorticklabels(), rotation=45)
    
    plt.tight_layout()
    plt.savefig(output_path, dpi=300, bbox_inches='tight', facecolor='white')
    plt.close()
    print(f"✅ COVID impact chart saved: {output_path}")
