import React, { useState, useEffect } from "react";
import API_BASE_URL from "../config";
import "./CovidDashboard.css";

function CovidDashboard() {
  const [covidData, setCovidData] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  useEffect(() => {
    let mounted = true;
    const fetchCovidData = async () => {
      try {
        setLoading(true);
        const res = await fetch(`${API_BASE_URL}/covid/summary`);
        if (!res.ok) throw new Error("Failed to fetch COVID data");
        const data = await res.json();
        if (mounted) setCovidData(data);
      } catch (err) {
        if (mounted) setError(err.message);
      } finally {
        if (mounted) setLoading(false);
      }
    };
    fetchCovidData();
    return () => {
      mounted = false;
    };
  }, []);

  if (loading)
    return (
      <div className="covid-container">
        <p>Loading comprehensive COVID analysis...</p>
      </div>
    );
  if (error)
    return (
      <div className="covid-container">
        <p>Error: {error}</p>
      </div>
    );

  const rawAnalysis = covidData?.enhanced_analysis?.comprehensive_analysis;

  const analysisBase = {
    global_context: {},
    nba_connection: {},
    key_insights: [],
    conclusion: { title: "", summary: "" },
  };

  let analysis = { ...analysisBase };

  if (rawAnalysis) {
    if (typeof rawAnalysis === "string") {
      analysis = {
        ...analysisBase,
        global_context: rawAnalysis,
        nba_connection: rawAnalysis,
      };
    } else if (typeof rawAnalysis === "object") {
      analysis = {
        global_context: rawAnalysis.global_context || {},
        nba_connection: rawAnalysis.nba_connection || {},
        key_insights: rawAnalysis.key_insights || rawAnalysis.keyInsights || [],
        conclusion: rawAnalysis.conclusion || { title: "", summary: "" },
      };

      if (rawAnalysis.pandemic_timeline) {
        analysis.nba_connection = {
          ...analysis.nba_connection,
          nba_as_pandemic_catalyst: {
            story: rawAnalysis.pandemic_timeline,
            timeline: Array.isArray(rawAnalysis.pandemic_timeline)
              ? rawAnalysis.pandemic_timeline
              : [rawAnalysis.pandemic_timeline],
          },
        };
      }
      if (rawAnalysis.nba_impact) {
        analysis.nba_connection = {
          ...analysis.nba_connection,
          unique_nba_innovations: {
            innovations: Array.isArray(rawAnalysis.nba_impact)
              ? rawAnalysis.nba_impact
              : [rawAnalysis.nba_impact],
          },
        };
      }
    }
  }

  return (
    <div className="covid-container">
      <h1>🌍 COVID-19: Global Pandemic Impact on NBA Basketball</h1>
      <p className="subtitle">{covidData?.insights?.subtitle}</p>
      <div className="highlight-banner">
        <p>
          <strong>{covidData?.insights?.highlight}</strong>
        </p>
      </div>

      <div className="covid-results">
        <section className="pandemic-overview">
          <h2>🌍 Global Pandemic Context</h2>
          <p className="overview-summary">
            {analysis?.global_context?.pandemic_overview?.summary ||
              (typeof analysis.global_context === "string"
                ? analysis.global_context
                : "Overview not available")}
          </p>
        </section>

        <section className="global-impacts">
          <h2>🌍 Worldwide Pandemic Impacts</h2>
          {analysis?.global_context?.global_impacts && (
            <div className="impacts-grid">
              {analysis.global_context.global_impacts.social && (
                <div className="impact-column">
                  <h4>Social</h4>
                  <ul>
                    {analysis.global_context.global_impacts.social.map(
                      (s, i) => (
                        <li key={`social-${i}`}>{s}</li>
                      )
                    )}
                  </ul>
                </div>
              )}
              {analysis.global_context.global_impacts.economic && (
                <div className="impact-column">
                  <h4>Economic</h4>
                  <ul>
                    {analysis.global_context.global_impacts.economic.map(
                      (e, i) => (
                        <li key={`econ-${i}`}>{e}</li>
                      )
                    )}
                  </ul>
                </div>
              )}
              {analysis.global_context.global_impacts.technological && (
                <div className="impact-column">
                  <h4>Technological</h4>
                  <ul>
                    {analysis.global_context.global_impacts.technological.map(
                      (t, i) => (
                        <li key={`tech-${i}`}>{t}</li>
                      )
                    )}
                  </ul>
                </div>
              )}
            </div>
          )}
        </section>

        <section className="nba-catalyst">
          <h2>📅 Pandemic Timeline & NBA Response</h2>
          <p className="catalyst-story">
            {analysis?.nba_connection?.nba_as_pandemic_catalyst?.story ||
              (typeof analysis.nba_connection === "string"
                ? analysis.nba_connection
                : "Timeline not available")}
          </p>
        </section>

        <section className="nba-innovations">
          <h2>🏀 NBA-Specific Impact Analysis</h2>
          <p className="nba-impact-summary">
            {analysis?.nba_connection?.unique_nba_innovations?.innovations?.join?.(
              " "
            ) ||
              analysis?.nba_connection?.unique_nba_innovations?.innovations ||
              (typeof analysis.nba_connection === "string"
                ? analysis.nba_connection
                : "")}
          </p>
        </section>

        {/* Key insights and statistics */}
        {analysis?.key_insights && (
          <section className="key-insights">
            <h2>🔎 Key Insights</h2>
            <ul>
              {analysis.key_insights.map((ki, idx) => (
                <li key={`ki-${idx}`}>{ki}</li>
              ))}
            </ul>
          </section>
        )}

        {analysis?.statistical_insights?.pandemic_scale && (
          <section className="stat-insights">
            <h2>📊 Statistical Highlights</h2>
            <div className="stats-grid">
              <div className="stat-card">
                <h4>Peak daily cases (US)</h4>
                <p>
                  {
                    analysis.statistical_insights.pandemic_scale
                      .peak_daily_cases_us
                  }
                </p>
              </div>
              <div className="stat-card">
                <h4>Total US cases</h4>
                <p>
                  {analysis.statistical_insights.pandemic_scale.total_us_cases}
                </p>
              </div>
              <div className="stat-card">
                <h4>Peak period</h4>
                <p>
                  {analysis.statistical_insights.pandemic_scale.peak_period}
                </p>
              </div>
              <div className="stat-card">
                <h4>Duration</h4>
                <p>{analysis.statistical_insights.pandemic_scale.duration}</p>
              </div>
            </div>
          </section>
        )}

        {covidData?.enhanced_analysis?.covid_data_summary && (
          <section className="covid-data-summary">
            <h2>🧾 COVID Data Summary (recent)</h2>
            <div className="summary-list">
              {Array.isArray(covidData.enhanced_analysis.covid_data_summary) ? (
                covidData.enhanced_analysis.covid_data_summary
                  .slice(0, 5)
                  .map((row, i) => (
                    <div key={`row-${i}`} className="summary-row">
                      <strong>{row.location}</strong>:{" "}
                      {row.new_cases.toLocaleString
                        ? row.new_cases.toLocaleString()
                        : row.new_cases}{" "}
                      new cases, {row.new_deaths} deaths
                    </div>
                  ))
              ) : (
                <div>No summary available</div>
              )}
            </div>
          </section>
        )}

        <section className="charts-section">
          <h2>📈 COVID-19 Global Trends Analysis</h2>
          {(covidData?.visualization_url ||
            covidData?.chart_url ||
            covidData?.chart_path) && (
            <img
              src={
                covidData.visualization_url ||
                covidData.chart_url ||
                covidData.chart_path
              }
              alt="COVID-19 Global Trends"
              className="covid-chart"
            />
          )}
        </section>

        <section className="conclusion">
          <h2>{analysis.conclusion.title}</h2>
          <p className="conclusion-summary">{analysis.conclusion.summary}</p>
        </section>
      </div>
    </div>
  );
}

export default CovidDashboard;
