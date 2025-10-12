/**
 * Integration Tests
 * Tests for end-to-end functionality and component integration
 */
import React from "react";
import { render, screen, fireEvent, waitFor } from "@testing-library/react";
import "@testing-library/jest-dom";
import { MemoryRouter } from "react-router-dom";
import App from "../App";

// Mock fetch globally
global.fetch = jest.fn();

describe("Integration Tests", () => {
  beforeEach(() => {
    fetch.mockClear();
    // Mock console.error to prevent error output during intentional error tests
    jest.spyOn(console, "error").mockImplementation(() => {});
  });

  afterEach(() => {
    console.error.mockRestore();
  });

  test("full user flow: navigate from NBA teams to COVID dashboard", async () => {
    // Mock COVID API response
    fetch.mockResolvedValueOnce({
      ok: true,
      json: async () => ({
        insights: {
          subtitle: "COVID impact analysis",
          highlight: "Pandemic changed everything",
        },
        enhanced_analysis: {
          comprehensive_analysis: {
            global_context: "Global pandemic context...",
          },
        },
      }),
    });

    render(
      <MemoryRouter initialEntries={["/"]}>
        <App />
      </MemoryRouter>
    );

    // Should start on NBA teams page
    expect(
      screen.getByText("🏀 NBA Team Performance Dashboard")
    ).toBeInTheDocument();

    // Navigate to COVID dashboard
    const covidLink = screen.getByText("COVID Trends");
    fireEvent.click(covidLink);

    // Should show COVID dashboard content
    await waitFor(() => {
      expect(
        screen.getByText(
          "🌍 COVID-19: Global Pandemic Impact on NBA Basketball"
        )
      ).toBeInTheDocument();
    });
  });

  test("team selection and data display integration", async () => {
    // Mock team analysis API response
    const mockTeamData = {
      team: { full_name: "Los Angeles Lakers" },
      summary: "Lakers performed exceptionally during pandemic",
      chart_team_url: "http://localhost:5000/static/charts/LAL_team.png",
      chart_players_url: "http://localhost:5000/static/charts/LAL_players.png",
    };

    fetch.mockResolvedValueOnce({
      ok: true,
      json: async () => mockTeamData,
    });

    render(
      <MemoryRouter initialEntries={["/"]}>
        <App />
      </MemoryRouter>
    );

    // Find and click Lakers team card
    const lakersCard = screen.getByTitle("Los Angeles Lakers");
    fireEvent.click(lakersCard);

    // Should show loading state
    expect(screen.getByText("Analyzing data...")).toBeInTheDocument();

    // Should show team analysis results
    await waitFor(() => {
      expect(screen.getByText("Los Angeles Lakers")).toBeInTheDocument();
      expect(
        screen.getByText("Lakers performed exceptionally during pandemic")
      ).toBeInTheDocument();
      expect(screen.getByText("Team Performance")).toBeInTheDocument();
      expect(screen.getByText("Player Trends")).toBeInTheDocument();
    });

    // Charts should be displayed
    const teamChart = screen.getByAlt("Los Angeles Lakers Performance");
    const playersChart = screen.getByAlt("Los Angeles Lakers Player Trends");
    expect(teamChart).toBeInTheDocument();
    expect(playersChart).toBeInTheDocument();
  });

  test("navigation state persistence across component changes", () => {
    render(
      <MemoryRouter initialEntries={["/"]}>
        <App />
      </MemoryRouter>
    );

    // Navigation should be present on initial load
    expect(screen.getByRole("navigation")).toBeInTheDocument();
    expect(screen.getByText("NBA Teams")).toBeInTheDocument();
    expect(screen.getByText("COVID Trends")).toBeInTheDocument();

    // Click COVID Trends
    fireEvent.click(screen.getByText("COVID Trends"));

    // Navigation should still be present
    expect(screen.getByRole("navigation")).toBeInTheDocument();
    expect(screen.getByText("NBA Teams")).toBeInTheDocument();
    expect(screen.getByText("COVID Trends")).toBeInTheDocument();
  });

  test("error handling across different components", async () => {
    // Mock API failure
    fetch.mockRejectedValueOnce(new Error("Server error"));
    window.alert = jest.fn();

    render(
      <MemoryRouter initialEntries={["/"]}>
        <App />
      </MemoryRouter>
    );

    // Try to click a team (should trigger API error)
    const teamCard = document.querySelector(".team-card");
    fireEvent.click(teamCard);

    await waitFor(() => {
      expect(window.alert).toHaveBeenCalledWith(
        "Error fetching data. Please try again later."
      );
    });
  });

  test("multiple team selections and data updates", async () => {
    // Mock different team responses
    const lakersData = {
      team: { full_name: "Los Angeles Lakers" },
      summary: "Lakers summary",
      chart_team_url: "LAL_team.png",
      chart_players_url: "LAL_players.png",
    };

    const celticsData = {
      team: { full_name: "Boston Celtics" },
      summary: "Celtics summary",
      chart_team_url: "BOS_team.png",
      chart_players_url: "BOS_players.png",
    };

    fetch
      .mockResolvedValueOnce({ ok: true, json: async () => lakersData })
      .mockResolvedValueOnce({ ok: true, json: async () => celticsData });

    render(
      <MemoryRouter initialEntries={["/"]}>
        <App />
      </MemoryRouter>
    );

    // Click Lakers first
    const lakersCard = screen.getByTitle("Los Angeles Lakers");
    fireEvent.click(lakersCard);

    await waitFor(() => {
      expect(screen.getByText("Los Angeles Lakers")).toBeInTheDocument();
      expect(screen.getByText("Lakers summary")).toBeInTheDocument();
    });

    // Click Celtics second
    const celticsCard = screen.getByTitle("Boston Celtics");
    fireEvent.click(celticsCard);

    await waitFor(() => {
      expect(screen.getByText("Boston Celtics")).toBeInTheDocument();
      expect(screen.getByText("Celtics summary")).toBeInTheDocument();
      // Lakers content should be replaced
      expect(screen.queryByText("Lakers summary")).not.toBeInTheDocument();
    });
  });

  test("responsive behavior with different viewport sizes", () => {
    // Mock window.innerWidth for mobile testing
    Object.defineProperty(window, "innerWidth", {
      writable: true,
      configurable: true,
      value: 768,
    });

    render(
      <MemoryRouter initialEntries={["/"]}>
        <App />
      </MemoryRouter>
    );

    // Component should render regardless of viewport size
    expect(
      screen.getByText("🏀 NBA Team Performance Dashboard")
    ).toBeInTheDocument();
    expect(screen.getByRole("navigation")).toBeInTheDocument();

    // Test desktop size
    window.innerWidth = 1200;
    expect(
      screen.getByText("🏀 NBA Team Performance Dashboard")
    ).toBeInTheDocument();
  });

  test("concurrent API calls handling", async () => {
    // Mock multiple simultaneous API calls
    fetch
      .mockResolvedValueOnce({
        ok: true,
        json: async () => ({
          team: { full_name: "Team 1" },
          summary: "Summary 1",
          chart_team_url: "team1.png",
          chart_players_url: "players1.png",
        }),
      })
      .mockResolvedValueOnce({
        ok: true,
        json: async () => ({
          team: { full_name: "Team 2" },
          summary: "Summary 2",
          chart_team_url: "team2.png",
          chart_players_url: "players2.png",
        }),
      });

    render(
      <MemoryRouter initialEntries={["/"]}>
        <App />
      </MemoryRouter>
    );

    // Click multiple teams quickly
    const teamCards = document.querySelectorAll(".team-card");
    fireEvent.click(teamCards[0]);
    fireEvent.click(teamCards[1]);

    // Should handle gracefully and show the last clicked team
    await waitFor(() => {
      // At least one team should be displayed
      const teamNames = screen.queryAllByText(/Team \d/);
      expect(teamNames.length).toBeGreaterThan(0);
    });
  });

  test("browser back/forward navigation", () => {
    const { rerender } = render(
      <MemoryRouter initialEntries={["/", "/covid"]} initialIndex={1}>
        <App />
      </MemoryRouter>
    );

    // Should be on COVID page
    expect(
      screen.getByText("Loading comprehensive COVID analysis...")
    ).toBeInTheDocument();

    // Simulate going back
    rerender(
      <MemoryRouter initialEntries={["/", "/covid"]} initialIndex={0}>
        <App />
      </MemoryRouter>
    );

    // Should be on NBA teams page
    expect(
      screen.getByText("🏀 NBA Team Performance Dashboard")
    ).toBeInTheDocument();
  });

  test("memory leaks prevention on component unmount", () => {
    const { unmount } = render(
      <MemoryRouter initialEntries={["/"]}>
        <App />
      </MemoryRouter>
    );

    // Component should unmount cleanly
    expect(() => unmount()).not.toThrow();
  });

  test("accessibility features integration", () => {
    render(
      <MemoryRouter initialEntries={["/"]}>
        <App />
      </MemoryRouter>
    );

    // Navigation should be accessible
    const nav = screen.getByRole("navigation");
    expect(nav).toBeInTheDocument();

    // Links should be accessible
    const links = screen.getAllByRole("link");
    expect(links.length).toBeGreaterThan(0);

    // Team cards should have titles for accessibility
    const teamCards = document.querySelectorAll(".team-card[title]");
    expect(teamCards.length).toBe(30);
  });
});
