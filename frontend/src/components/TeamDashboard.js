import React, { useState } from "react";
import API_BASE_URL from "../config";
import "./TeamDashboard.css";

const teams = [
  { abbr: "ATL", name: "Atlanta Hawks" },
  { abbr: "BOS", name: "Boston Celtics" },
  { abbr: "BKN", name: "Brooklyn Nets" },
  { abbr: "LAL", name: "Los Angeles Lakers" },
  { abbr: "GSW", name: "Golden State Warriors" },
  { abbr: "MIA", name: "Miami Heat" },
  { abbr: "MIL", name: "Milwaukee Bucks" },
  { abbr: "NYK", name: "New York Knicks" },
  { abbr: "PHX", name: "Phoenix Suns" },
  { abbr: "DEN", name: "Denver Nuggets" },
  { abbr: "SAS", name: "San Antonio Spurs" },
  { abbr: "TOR", name: "Toronto Raptors" },
  { abbr: "CHI", name: "Chicago Bulls" },
  { abbr: "CLE", name: "Cleveland Cavaliers" },
  { abbr: "DAL", name: "Dallas Mavericks" },
  { abbr: "MEM", name: "Memphis Grizzlies" },
  { abbr: "MIN", name: "Minnesota Timberwolves" },
  { abbr: "NOP", name: "New Orleans Pelicans" },
  { abbr: "OKC", name: "Oklahoma City Thunder" },
  { abbr: "POR", name: "Portland Trail Blazers" },
  { abbr: "UTA", name: "Utah Jazz" },
  { abbr: "WAS", name: "Washington Wizards" },
  { abbr: "CHA", name: "Charlotte Hornets" },
  { abbr: "DET", name: "Detroit Pistons" },
  { abbr: "HOU", name: "Houston Rockets" },
  { abbr: "IND", name: "Indiana Pacers" },
  { abbr: "LAC", name: "Los Angeles Clippers" },
  { abbr: "ORL", name: "Orlando Magic" },
  { abbr: "PHI", name: "Philadelphia 76ers" },
  { abbr: "SAC", name: "Sacramento Kings" },
];

function TeamDashboard() {
  const [teamData, setTeamData] = useState(null);
  const [loading, setLoading] = useState(false);

  // ESPN logo mapping for teams with different abbreviations
  const getESPNLogoCode = (abbr) => {
    const logoMap = {
      NOP: "no", // New Orleans Pelicans
      GSW: "gs", // Golden State Warriors
      SAS: "sa", // San Antonio Spurs
      NYK: "ny", // New York Knicks
      PHX: "phx", // Phoenix Suns
      UTA: "utah", // Utah Jazz
      BKN: "bkn", // Brooklyn Nets
      CHA: "cha", // Charlotte Hornets
    };
    return logoMap[abbr] || abbr.toLowerCase();
  };

  const handleTeamClick = async (abbr) => {
    setLoading(true);
    try {
      // Call the combined endpoint - it returns both team + player stats + charts
      const res = await fetch(`${API_BASE_URL}/combined/${abbr}`);
      if (!res.ok) throw new Error("Failed to fetch data");
      const data = await res.json();
      setTeamData(data);
    } catch (err) {
      console.error("Error fetching combined data:", err);
      alert("Error fetching data. Please try again later.");
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="dashboard-container">
      <h1 className="title">NBA Team Performance Dashboard</h1>
      <p className="subtitle">
        Click a team to analyze its pandemic-era performance
      </p>

      <div className="team-grid" style={{ display: "grid" }}>
        {teams.map((team) => (
          <div
            key={team.abbr}
            className="team-card logo-card"
            onClick={() => handleTeamClick(team.abbr)}
            title={team.name} // Show team name on hover
          >
            <div className="team-logo">
              <img
                src={`${
                  process.env.REACT_APP_ESPN_LOGO_BASE_URL ||
                  "https://a.espncdn.com/i/teamlogos/nba/500"
                }/${getESPNLogoCode(team.abbr)}.png`}
                alt={team.name}
                onError={(e) => {
                  // First fallback: Try different logo services
                  if (e.target.src.includes("espncdn")) {
                    e.target.src = `${
                      process.env.REACT_APP_FIVESTORE_LOGO_BASE_URL ||
                      "https://logos.fivestore.digital/nba"
                    }/${team.abbr.toLowerCase()}.svg`;
                  } else if (e.target.src.includes("fivestore")) {
                    // Second fallback: Use NBA's official logos
                    e.target.src = `${
                      process.env.REACT_APP_NBA_LOGO_BASE_URL ||
                      "https://cdn.nba.com/logos/nba"
                    }/1610612${
                      team.abbr === "ATL"
                        ? "737"
                        : team.abbr === "BOS"
                          ? "738"
                          : team.abbr === "CLE"
                            ? "739"
                            : team.abbr === "NOP"
                              ? "740"
                              : team.abbr === "CHI"
                                ? "741"
                                : team.abbr === "DAL"
                                  ? "742"
                                  : team.abbr === "DEN"
                                    ? "743"
                                    : team.abbr === "DET"
                                      ? "765"
                                      : team.abbr === "GSW"
                                        ? "744"
                                        : team.abbr === "HOU"
                                          ? "745"
                                          : team.abbr === "IND"
                                            ? "754"
                                            : team.abbr === "LAC"
                                              ? "746"
                                              : team.abbr === "LAL"
                                                ? "747"
                                                : team.abbr === "MEM"
                                                  ? "763"
                                                  : team.abbr === "MIA"
                                                    ? "748"
                                                    : team.abbr === "MIL"
                                                      ? "749"
                                                      : team.abbr === "MIN"
                                                        ? "750"
                                                        : team.abbr === "NYK"
                                                          ? "752"
                                                          : team.abbr === "OKC"
                                                            ? "760"
                                                            : team.abbr ===
                                                                "ORL"
                                                              ? "753"
                                                              : team.abbr ===
                                                                  "PHI"
                                                                ? "755"
                                                                : team.abbr ===
                                                                    "POR"
                                                                  ? "757"
                                                                  : team.abbr ===
                                                                      "SAC"
                                                                    ? "758"
                                                                    : team.abbr ===
                                                                        "SAS"
                                                                      ? "759"
                                                                      : team.abbr ===
                                                                          "TOR"
                                                                        ? "761"
                                                                        : team.abbr ===
                                                                            "UTA"
                                                                          ? "762"
                                                                          : team.abbr ===
                                                                              "WAS"
                                                                            ? "764"
                                                                            : team.abbr ===
                                                                                "CHA"
                                                                              ? "766"
                                                                              : team.abbr ===
                                                                                  "BKN"
                                                                                ? "751"
                                                                                : team.abbr ===
                                                                                    "PHX"
                                                                                  ? "756"
                                                                                  : "737"
                    }/global/L/logo.svg`;
                  } else {
                    // Final fallback: Simple text-based logo
                    e.target.style.display = "none";
                    e.target.parentNode.innerHTML = `<div style="
                      width: 60px; height: 60px; 
                      background: linear-gradient(135deg, #1e40af, #3b82f6);
                      border-radius: 50%; 
                      display: flex; 
                      align-items: center; 
                      justify-content: center;
                      color: white; 
                      font-weight: bold;
                      font-size: 14px;
                    ">${team.abbr}</div>`;
                  }
                }}
              />
            </div>
            <div className="team-name-overlay">{team.abbr}</div>
          </div>
        ))}
      </div>

      {loading && <div className="loader">Analyzing data...</div>}

      {teamData && (
        <div className="results-card">
          <h2>{teamData.team?.full_name}</h2>
          <p>{teamData.summary}</p>

          {/* --- Charts Side by Side --- */}
          <div className="charts-container">
            <div className="chart-section">
              <h3>Team Performance</h3>
              <img
                src={teamData.chart_team_url}
                alt={`${teamData.team?.full_name} Performance`}
                className="chart-image"
              />
            </div>

            <div className="chart-section">
              <h3>Player Trends</h3>
              <img
                src={teamData.chart_players_url}
                alt={`${teamData.team?.full_name} Player Trends`}
                className="chart-image"
              />
            </div>
          </div>
        </div>
      )}
    </div>
  );
}

export default TeamDashboard;
