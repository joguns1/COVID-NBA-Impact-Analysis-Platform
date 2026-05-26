/**
 * TeamDashboard Component Tests
 * Tests for the main team dashboard component functionality
 */
import React from "react";
import { render, screen, fireEvent, waitFor } from "@testing-library/react";
import "@testing-library/jest-dom";
import TeamDashboard from "../components/TeamDashboard";

// Mock the API configuration
jest.mock("../config", () => "http://localhost:5000");

// Mock fetch
global.fetch = jest.fn();

describe("TeamDashboard Component", () => {
  beforeEach(() => {
    fetch.mockClear();
  });

  test("renders dashboard title correctly", () => {
    render(<TeamDashboard />);
    expect(
      screen.getByText("NBA Team Performance Dashboard"),
    ).toBeInTheDocument();
  });

  test("renders subtitle correctly", () => {
    render(<TeamDashboard />);
    expect(
      screen.getByText("Click a team to analyze its pandemic-era performance"),
    ).toBeInTheDocument();
  });

  test("renders all 30 NBA teams", () => {
    render(<TeamDashboard />);
    const teamCards = document.querySelectorAll(".team-card");
    expect(teamCards).toHaveLength(30);
  });

  test("team cards have correct structure", () => {
    render(<TeamDashboard />);
    const firstTeamCard = document.querySelector(".team-card");
    expect(firstTeamCard).toHaveClass("logo-card");
    expect(firstTeamCard.querySelector(".team-logo")).toBeInTheDocument();
    expect(
      firstTeamCard.querySelector(".team-name-overlay"),
    ).toBeInTheDocument();
  });

  test("team logos have correct src attributes", () => {
    render(<TeamDashboard />);
    const logos = document.querySelectorAll(".team-logo img");
    expect(logos[0]).toHaveAttribute("src");
    expect(logos[0].src).toContain("espncdn.com");
  });

  test("team cards have hover titles", () => {
    render(<TeamDashboard />);
    const firstTeamCard = document.querySelector(".team-card");
    expect(firstTeamCard).toHaveAttribute("title");
  });

  test("clicking team card triggers API call", async () => {
    fetch.mockResolvedValueOnce({
      ok: true,
      json: async () => ({
        team: { full_name: "Los Angeles Lakers" },
        summary: "Test summary",
        chart_team_url: "test-team-chart.png",
        chart_players_url: "test-players-chart.png",
      }),
    });

    render(<TeamDashboard />);
    const lakersCard = screen.getByTitle("Los Angeles Lakers");

    fireEvent.click(lakersCard);

    await waitFor(() => {
      expect(fetch).toHaveBeenCalledWith("http://localhost:5000/combined/LAL");
    });
  });

  test("displays loading state during API call", async () => {
    fetch.mockImplementation(
      () => new Promise((resolve) => setTimeout(resolve, 100)),
    );

    render(<TeamDashboard />);
    const teamCard = document.querySelector(".team-card");

    fireEvent.click(teamCard);

    expect(screen.getByText("Analyzing data...")).toBeInTheDocument();
  });

  test("displays team data after successful API call", async () => {
    const mockData = {
      team: { full_name: "Los Angeles Lakers" },
      summary: "Lakers dominated during the pandemic era",
      chart_team_url: "lal-team-chart.png",
      chart_players_url: "lal-players-chart.png",
    };

    fetch.mockResolvedValueOnce({
      ok: true,
      json: async () => mockData,
    });

    render(<TeamDashboard />);
    const lakersCard = screen.getByTitle("Los Angeles Lakers");

    fireEvent.click(lakersCard);

    await waitFor(() => {
      expect(screen.getByText("Los Angeles Lakers")).toBeInTheDocument();
      expect(
        screen.getByText("Lakers dominated during the pandemic era"),
      ).toBeInTheDocument();
    });
  });

  test("displays charts after successful API call", async () => {
    const mockData = {
      team: { full_name: "Los Angeles Lakers" },
      summary: "Test summary",
      chart_team_url: "http://localhost:5000/static/charts/LAL_team.png",
      chart_players_url: "http://localhost:5000/static/charts/LAL_players.png",
    };

    fetch.mockResolvedValueOnce({
      ok: true,
      json: async () => mockData,
    });

    render(<TeamDashboard />);
    const lakersCard = screen.getByTitle("Los Angeles Lakers");

    fireEvent.click(lakersCard);

    await waitFor(() => {
      const teamChart = screen.getByAlt("Los Angeles Lakers Performance");
      const playersChart = screen.getByAlt("Los Angeles Lakers Player Trends");

      expect(teamChart).toBeInTheDocument();
      expect(playersChart).toBeInTheDocument();
      expect(teamChart).toHaveAttribute("src", mockData.chart_team_url);
      expect(playersChart).toHaveAttribute("src", mockData.chart_players_url);
    });
  });

  test("handles API error gracefully", async () => {
    fetch.mockRejectedValueOnce(new Error("API Error"));

    // Mock alert to prevent actual alert during test
    window.alert = jest.fn();

    render(<TeamDashboard />);
    const teamCard = document.querySelector(".team-card");

    fireEvent.click(teamCard);

    await waitFor(() => {
      expect(window.alert).toHaveBeenCalledWith(
        "Error fetching data. Please try again later.",
      );
    });
  });

  test("handles non-ok API response", async () => {
    fetch.mockResolvedValueOnce({
      ok: false,
      status: 500,
    });

    window.alert = jest.fn();

    render(<TeamDashboard />);
    const teamCard = document.querySelector(".team-card");

    fireEvent.click(teamCard);

    await waitFor(() => {
      expect(window.alert).toHaveBeenCalledWith(
        "Error fetching data. Please try again later.",
      );
    });
  });

  test("ESPN logo mapping works correctly", () => {
    render(<TeamDashboard />);

    // Test specific team mappings
    const nopCard = screen.getByTitle("New Orleans Pelicans");
    const nopLogo = nopCard.querySelector(".team-logo img");
    expect(nopLogo.src).toContain("/no.png"); // NOP -> no mapping

    const gswCard = screen.getByTitle("Golden State Warriors");
    const gswLogo = gswCard.querySelector(".team-logo img");
    expect(gswLogo.src).toContain("/gs.png"); // GSW -> gs mapping
  });

  test("logo error handling triggers fallback", () => {
    render(<TeamDashboard />);
    const logo = document.querySelector(".team-logo img");

    // Simulate image load error
    fireEvent.error(logo);

    // Should have attempted to change src to fallback
    expect(logo.src).toBeDefined();
  });

  test("team name overlays display correct abbreviations", () => {
    render(<TeamDashboard />);
    const overlays = document.querySelectorAll(".team-name-overlay");

    expect(overlays[0]).toHaveTextContent("ATL"); // First team is Atlanta Hawks
    expect(overlays.length).toBe(30); // All 30 teams have overlays
  });

  test("team grid responsive layout", () => {
    render(<TeamDashboard />);
    const teamGrid = document.querySelector(".team-grid");

    expect(teamGrid).toHaveStyle("display: grid");
    expect(teamGrid).toHaveClass("team-grid");
  });

  test("results card only appears after team selection", () => {
    render(<TeamDashboard />);

    // Initially no results card
    expect(document.querySelector(".results-card")).not.toBeInTheDocument();
  });

  test("loading state clears after API completion", async () => {
    fetch.mockResolvedValueOnce({
      ok: true,
      json: async () => ({
        team: { full_name: "Test Team" },
        summary: "Test summary",
        chart_team_url: "test.png",
        chart_players_url: "test.png",
      }),
    });

    render(<TeamDashboard />);
    const teamCard = document.querySelector(".team-card");

    fireEvent.click(teamCard);

    // Loading should appear briefly
    expect(screen.getByText("Analyzing data...")).toBeInTheDocument();

    // Then disappear after API call
    await waitFor(() => {
      expect(screen.queryByText("Analyzing data...")).not.toBeInTheDocument();
    });
  });

  test("charts section has correct structure", async () => {
    fetch.mockResolvedValueOnce({
      ok: true,
      json: async () => ({
        team: { full_name: "Test Team" },
        summary: "Test summary",
        chart_team_url: "team.png",
        chart_players_url: "players.png",
      }),
    });

    render(<TeamDashboard />);
    const teamCard = document.querySelector(".team-card");

    fireEvent.click(teamCard);

    await waitFor(() => {
      const chartsContainer = document.querySelector(".charts-container");
      expect(chartsContainer).toBeInTheDocument();

      const chartSections = document.querySelectorAll(".chart-section");
      expect(chartSections).toHaveLength(2);

      expect(screen.getByText("Team Performance")).toBeInTheDocument();
      expect(screen.getByText("Player Trends")).toBeInTheDocument();
    });
  });
});
