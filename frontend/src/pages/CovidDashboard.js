import React, { useState, useEffect } from "react";
import API_BASE_URL from "../config";
import "./CovidDashboard.css";

function CovidDashboard() {
  const [covidData, setCovidData] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  useEffect(() => {
    const fetchCovidData = async () => {
      try {
        setLoading(true);
        const res = await fetch(`${API_BASE_URL}/covid/summary`);
        if (!res.ok) throw new Error("Failed to fetch COVID data");
        const data = await res.json();
        setCovidData(data);
      } catch (err) {
        setError(err.message);
      } finally {
        setLoading(false);
      }
    };
    fetchCovidData();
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

  const analysis = covidData?.enhanced_analysis?.comprehensive_analysis;

  return (
    <div className="covid-container">
      <h1>🌍 COVID-19: Global Pandemic Impact on NBA Basketball</h1>
      <p className="subtitle">{covidData?.insights?.subtitle}</p>
      <div className="highlight-banner">
        <p>
          <strong>{covidData?.insights?.highlight}</strong>
        </p>
      </div>

      {analysis && (
        <div className="covid-results">
          {/* Global Pandemic Overview */}
          <section className="pandemic-overview">
            <h2>{analysis.global_context.pandemic_overview.title}</h2>
            <p className="overview-summary">
              {analysis.global_context.pandemic_overview.summary}
            </p>
            <div className="key-facts">
              <h3>Key Global Facts:</h3>
              <ul>
                {analysis.global_context.pandemic_overview.key_facts.map(
                  (fact, index) => (
                    <li key={index}>{fact}</li>
                  )
                )}
              </ul>
            </div>
          </section>

          {/* Global Impacts */}
          <section className="global-impacts">
            <h2>🌍 Worldwide Pandemic Impacts</h2>
            <div className="impact-categories">
              <div className="impact-category">
                <h3>👥 Social Impact</h3>
                <ul>
                  {analysis.global_context.global_impacts.social.map(
                    (impact, index) => (
                      <li key={index}>{impact}</li>
                    )
                  )}
                </ul>
              </div>
              <div className="impact-category">
                <h3>💰 Economic Impact</h3>
                <ul>
                  {analysis.global_context.global_impacts.economic.map(
                    (impact, index) => (
                      <li key={index}>{impact}</li>
                    )
                  )}
                </ul>
              </div>
              <div className="impact-category">
                <h3>💻 Technology Impact</h3>
                <ul>
                  {analysis.global_context.global_impacts.technological.map(
                    (impact, index) => (
                      <li key={index}>{impact}</li>
                    )
                  )}
                </ul>
              </div>
            </div>
          </section>

          {/* Sports Industry Impact */}
          <section className="sports-impact">
            <h2>🏆 Sports Industry Devastation</h2>
            <p>
              {analysis.global_context.sports_industry_devastation.overview}
            </p>
            <div className="sports-impacts">
              <div className="sports-category">
                <h3>Global Sports Impacts</h3>
                <ul>
                  {analysis.global_context.sports_industry_devastation.global_sports_impacts.map(
                    (impact, index) => (
                      <li key={index}>{impact}</li>
                    )
                  )}
                </ul>
              </div>
              <div className="sports-category">
                <h3>Financial Devastation</h3>
                <ul>
                  {analysis.global_context.sports_industry_devastation.financial_devastation.map(
                    (impact, index) => (
                      <li key={index}>{impact}</li>
                    )
                  )}
                </ul>
              </div>
            </div>
          </section>

          {/* NBA as Catalyst */}
          <section className="nba-catalyst">
            <h2>{analysis.nba_connection.nba_as_pandemic_catalyst.title}</h2>
            <p className="catalyst-story">
              {analysis.nba_connection.nba_as_pandemic_catalyst.story}
            </p>
            <div className="timeline">
              <h3>Timeline of Sports Shutdown:</h3>
              <ul className="timeline-list">
                {analysis.nba_connection.nba_as_pandemic_catalyst.timeline.map(
                  (event, index) => (
                    <li key={index}>{event}</li>
                  )
                )}
              </ul>
            </div>
          </section>

          {/* NBA Innovations */}
          <section className="nba-innovations">
            <h2>{analysis.nba_connection.unique_nba_innovations.title}</h2>
            <ul className="innovations-list">
              {analysis.nba_connection.unique_nba_innovations.innovations.map(
                (innovation, index) => (
                  <li key={index}>{innovation}</li>
                )
              )}
            </ul>
          </section>

          {/* Key Insights */}
          <section className="key-insights">
            <h2>🔍 Key Insights</h2>
            <ul className="insights-list">
              {analysis.key_insights.map((insight, index) => (
                <li key={index}>{insight}</li>
              ))}
            </ul>
          </section>

          {/* Charts */}
          <section className="charts-section">
            <h2>📊 COVID-19 Data Visualization</h2>
            {covidData.chart_url && (
              <img
                src={covidData.chart_url}
                alt="COVID Trends Chart"
                className="covid-chart"
              />
            )}
          </section>

          {/* Lasting Changes */}
          <section className="lasting-changes">
            <h2>🔄 Lasting Changes in the NBA</h2>
            <div className="changes-categories">
              <div className="change-category">
                <h3>🏥 Operational Changes</h3>
                <ul>
                  {analysis.nba_connection.lasting_changes.operational.map(
                    (change, index) => (
                      <li key={index}>{change}</li>
                    )
                  )}
                </ul>
              </div>
              <div className="change-category">
                <h3>💼 Business Model Changes</h3>
                <ul>
                  {analysis.nba_connection.lasting_changes.business_model.map(
                    (change, index) => (
                      <li key={index}>{change}</li>
                    )
                  )}
                </ul>
              </div>
              <div className="change-category">
                <h3>🎭 Cultural Changes</h3>
                <ul>
                  {analysis.nba_connection.lasting_changes.cultural.map(
                    (change, index) => (
                      <li key={index}>{change}</li>
                    )
                  )}
                </ul>
              </div>
            </div>
          </section>

          {/* Conclusion */}
          <section className="conclusion">
            <h2>{analysis.conclusion.title}</h2>
            <p className="conclusion-summary">{analysis.conclusion.summary}</p>
          </section>
        </div>
      )}
    </div>
  );
}

export default CovidDashboard;
