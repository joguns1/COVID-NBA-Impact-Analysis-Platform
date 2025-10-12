import socket
import os
from flask import Flask, jsonify, send_from_directory
from flask_cors import CORS
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Force IPv4 DNS resolution to avoid getaddrinfo failures
orig_getaddrinfo = socket.getaddrinfo
def ipv4_only_getaddrinfo(host, port, family=0, type=0, proto=0, flags=0):
    return orig_getaddrinfo(host, port, socket.AF_INET, type, proto, flags)
socket.getaddrinfo = ipv4_only_getaddrinfo

# Local imports
from analysis.nba_analysis import get_team_analysis, get_player_trends
from analysis.covid_analysis import get_covid_data, analyze_covid, analyze_comprehensive_covid_impact
from analysis.visualizations import plot_player_trends, plot_team_performance, plot_covid_trends

app = Flask(__name__)
CORS(app)

# -------------------------------------------------------------------
# Root Endpoint
# -------------------------------------------------------------------
@app.route("/")
def home():
    return {"message": "COVID × NBA API is running successfully!"}

@app.route("/health")
def health_check():
    """Health check endpoint for container monitoring."""
    return {
        "status": "healthy",
        "service": "COVID-NBA Backend API",
        "version": "1.0.0"
    }, 200

# -------------------------------------------------------------------
#  NBA Routes
# -------------------------------------------------------------------
@app.route("/nba/<team_abbr>", methods=["GET"])
def nba_team(team_abbr):
    """Return team performance trend (2018–2023)."""
    result = get_team_analysis(team_abbr.upper())
    return jsonify(result)


# -------------------------------------------------------------------
# Legacy /teams and /team endpoints (kept for backward compatibility and tests)
# -------------------------------------------------------------------
@app.route('/teams', methods=['GET'])
def teams_list():
    """Return a simple list of supported teams (abbr and display name)."""
    try:
        # Use teams mapping if available; otherwise return a small default list
        try:
            from analysis.teams_mapping import NBA_TEAM_IDS
            teams_out = [{'abbr': k, 'name': f"{k} Team"} for k in NBA_TEAM_IDS.keys()]
        except Exception:
            teams_out = [
                {'abbr': 'LAL', 'name': 'Los Angeles Lakers'},
                {'abbr': 'GSW', 'name': 'Golden State Warriors'},
                {'abbr': 'BOS', 'name': 'Boston Celtics'}
            ]

        return jsonify(teams_out)
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/team/<team_abbr>', methods=['GET'])
def team_legacy(team_abbr):
    """Legacy single-team endpoint that mirrors /nba/<team_abbr> for backward compatibility."""
    try:
        # Validate team abbreviation against known mapping when possible
        try:
            from analysis.teams_mapping import NBA_TEAM_IDS
            if team_abbr.upper() not in NBA_TEAM_IDS:
                return jsonify({'error': f"Team '{team_abbr}' not found"}), 500
        except Exception:
            # If mapping isn't available, fall back to attempting analysis
            pass

        result = get_team_analysis(team_abbr.upper())
        return jsonify(result)
    except Exception as e:
        print(f"⚠️ Legacy team endpoint error for {team_abbr}: {e}")
        return jsonify({'error': str(e)}), 500


@app.route("/nba/<team_abbr>/players", methods=["GET"])
def nba_team_players(team_abbr):
    """Return player performance trend for a given team."""
    result = get_player_trends(team_abbr.upper())
    return jsonify(result)

# -------------------------------------------------------------------
#  Combined Dashboard Route (Team + Players)
# -------------------------------------------------------------------
@app.route("/combined/<team_abbr>", methods=["GET"])
def combined(team_abbr):
    """Return both team and player charts in one API call."""
    try:
        # Validate team abbreviation against mapping when available
        try:
            from analysis.teams_mapping import NBA_TEAM_IDS
            if team_abbr.upper() not in NBA_TEAM_IDS:
                return jsonify({'error': f"Team '{team_abbr}' not found"}), 404
        except Exception:
            pass
        team_perf = get_team_analysis(team_abbr.upper())
        player_tr = get_player_trends(team_abbr.upper())

        return jsonify({
            "team": team_perf.get("team"),
            "summary": team_perf.get("summary"),
            "chart_team_url": team_perf.get("chart_url"),
            "chart_players_url": player_tr.get("chart_url"),
            "player_stats": player_tr.get("player_stats", [])
        })
    except Exception as e:
        print(f"⚠️ Combined route error: {e}")
        return jsonify({"error": str(e)}), 500

# -------------------------------------------------------------------
# Fast Performance Test Route
# -------------------------------------------------------------------
@app.route("/performance/<team_abbr>", methods=["GET"])
def performance_test(team_abbr):
    """Quick performance test for team analysis only."""
    import time
    start_time = time.time()
    
    try:
        result = get_team_analysis(team_abbr.upper())
        elapsed = time.time() - start_time
        
        return jsonify({
            "status": "success",
            "team": team_abbr.upper(),
            "processing_time": f"{elapsed:.1f}s",
            "summary": result.get("summary", ""),
            "cached_data_used": "📂" in str(result.get("summary", "")),
            "chart_url": result.get("chart_url", "")
        })
    except Exception as e:
        elapsed = time.time() - start_time
        return jsonify({
            "status": "error", 
            "error": str(e),
            "processing_time": f"{elapsed:.1f}s"
        }), 500
        return jsonify({"error": str(e)}), 500

# -------------------------------------------------------------------
# COVID Routes
# -------------------------------------------------------------------
@app.route("/covid/summary", methods=["GET"])
def covid_summary():
    """Return enhanced COVID analysis with global pandemic context and NBA impacts."""
    try:
        # Get comprehensive COVID analysis with global context
        comprehensive_analysis = analyze_comprehensive_covid_impact()
        
        # Get basic COVID data for chart generation
        df = get_covid_data()

        # If get_covid_data returned a dict (tests sometimes mock with dict), skip plotting
        chart_path = "covid_trends.png"
        try:
            if hasattr(df, 'columns'):
                os.makedirs("static/charts", exist_ok=True)
                plot_covid_trends(df, f"static/charts/{chart_path}")
        except Exception as plot_err:
            print(f"⚠️ Could not generate COVID chart: {plot_err}")

        # Provide both modern and legacy keys expected by tests
        return jsonify({
            "enhanced_analysis": comprehensive_analysis,
            "analysis": comprehensive_analysis,  # legacy alias
            "chart_path": f"{os.getenv('API_BASE_URL', 'http://127.0.0.1:5000')}/charts/{chart_path}",
            "chart_url": f"{os.getenv('API_BASE_URL', 'http://127.0.0.1:5000')}/charts/{chart_path}",
            "insights": {
                "title": "COVID-19: Global Pandemic Impact on NBA Basketball",
                "subtitle": "From worldwide crisis to basketball innovation and recovery",
                "highlight": "The NBA's March 11, 2020 suspension became the catalyst that shut down global sports, but also pioneered the path back to normalcy."
            }
        })
    except Exception as e:
        print(f"❌ Error in covid_summary: {e}")
        return jsonify({"error": "Unable to generate comprehensive COVID analysis", "details": str(e)}), 500

@app.route("/covid/insights", methods=["GET"])
def covid_insights():
    """Return formatted COVID insights for easy reading."""
    try:
        analysis = analyze_comprehensive_covid_impact()
        
        formatted_response = {
            "title": "🌍 COVID-19 Global Pandemic & NBA Impact Analysis",
            "global_overview": analysis["comprehensive_analysis"]["global_context"]["pandemic_overview"],
            "global_impacts": analysis["comprehensive_analysis"]["global_context"]["global_impacts"],
            "sports_devastation": analysis["comprehensive_analysis"]["global_context"]["sports_industry_devastation"],
            "nba_catalyst": analysis["comprehensive_analysis"]["nba_connection"]["nba_as_pandemic_catalyst"],
            "nba_innovations": analysis["comprehensive_analysis"]["nba_connection"]["unique_nba_innovations"],
            "lasting_changes": analysis["comprehensive_analysis"]["nba_connection"]["lasting_changes"],
            "key_insights": analysis["comprehensive_analysis"]["key_insights"],
            "conclusion": analysis["comprehensive_analysis"]["conclusion"],
            "statistical_summary": analysis["comprehensive_analysis"]["statistical_insights"]
        }
        
        return jsonify(formatted_response)
    except Exception as e:
        print(f"❌ Error in covid_insights: {e}")
        return jsonify({"error": "Unable to generate COVID insights", "details": str(e)}), 500

# -------------------------------------------------------------------
# 📊 Static Chart Serving
# -------------------------------------------------------------------
@app.route("/charts/<path:filename>")
def get_chart(filename):
    """Serve generated chart images from /static/charts."""
    return send_from_directory("static/charts", filename)

# -------------------------------------------------------------------
# App Runner
# -------------------------------------------------------------------
if __name__ == "__main__":
    os.makedirs("static/charts", exist_ok=True)
    host = os.getenv('FLASK_HOST', '127.0.0.1')
    port = int(os.getenv('FLASK_PORT', 5000))
    debug = os.getenv('FLASK_DEBUG', 'True').lower() == 'true'
    app.run(host=host, port=port, debug=debug)
