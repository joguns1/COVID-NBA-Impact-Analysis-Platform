/**
 * CovidDashboard Component Tests
 * Tests for the COVID dashboard page functionality
 */
import React from "react";
import { render, screen, waitFor } from "@testing-library/react";
import "@testing-library/jest-dom";
import CovidDashboard from "../pages/CovidDashboard";

// Mock the API configuration
jest.mock("../config", () => "http://localhost:5000");

// Mock fetch
global.fetch = jest.fn();

describe("CovidDashboard Component", () => {
  beforeEach(() => {
    fetch.mockClear();
  });

  test("renders loading state initially", () => {
    fetch.mockImplementation(() => new Promise(() => {})); // Never resolves

    render(<CovidDashboard />);
    expect(
      screen.getByText("Loading comprehensive COVID analysis...")
    ).toBeInTheDocument();
  });

  test("renders error state when API fails", async () => {
    fetch.mockRejectedValueOnce(new Error("Network error"));

    render(<CovidDashboard />);

    await waitFor(() => {
      expect(screen.getByText("Error: Network error")).toBeInTheDocument();
    });
  });

  test("renders error state for non-ok response", async () => {
    fetch.mockResolvedValueOnce({
      ok: false,
      status: 500,
    });

    render(<CovidDashboard />);

    await waitFor(() => {
      expect(
        screen.getByText("Error: Failed to fetch COVID data")
      ).toBeInTheDocument();
    });
  });

  test("renders COVID dashboard content after successful API call", async () => {
    const mockData = {
      insights: {
        subtitle: "Analyzing the impact of COVID-19 on professional basketball",
        highlight: "The pandemic reshaped the NBA landscape permanently",
      },
      enhanced_analysis: {
        comprehensive_analysis: {
          global_context: "COVID-19 emerged as a global pandemic in 2020...",
          pandemic_timeline: "March 2020: WHO declares pandemic...",
          nba_impact: "The NBA was among the first major sports leagues...",
        },
      },
      visualization_url: "http://localhost:5000/static/plots/covid_trends.png",
    };

    fetch.mockResolvedValueOnce({
      ok: true,
      json: async () => mockData,
    });

    render(<CovidDashboard />);

    await waitFor(() => {
      expect(
        screen.getByText(
          "🌍 COVID-19: Global Pandemic Impact on NBA Basketball"
        )
      ).toBeInTheDocument();
      expect(
        screen.getByText(
          "Analyzing the impact of COVID-19 on professional basketball"
        )
      ).toBeInTheDocument();
      expect(
        screen.getByText("The pandemic reshaped the NBA landscape permanently")
      ).toBeInTheDocument();
    });
  });

  test("displays global context section when available", async () => {
    const mockData = {
      insights: { subtitle: "Test", highlight: "Test" },
      enhanced_analysis: {
        comprehensive_analysis: {
          global_context:
            "COVID-19 emerged as a global pandemic affecting all aspects of society...",
        },
      },
    };

    fetch.mockResolvedValueOnce({
      ok: true,
      json: async () => mockData,
    });

    render(<CovidDashboard />);

    await waitFor(() => {
      expect(
        screen.getByText("🌍 Global Pandemic Context")
      ).toBeInTheDocument();
      expect(
        screen.getByText(/COVID-19 emerged as a global pandemic/)
      ).toBeInTheDocument();
    });
  });

  test("displays pandemic timeline section when available", async () => {
    const mockData = {
      insights: { subtitle: "Test", highlight: "Test" },
      enhanced_analysis: {
        comprehensive_analysis: {
          pandemic_timeline:
            "March 2020: WHO declares pandemic; NBA suspends season...",
        },
      },
    };

    fetch.mockResolvedValueOnce({
      ok: true,
      json: async () => mockData,
    });

    render(<CovidDashboard />);

    await waitFor(() => {
      expect(
        screen.getByText("📅 Pandemic Timeline & NBA Response")
      ).toBeInTheDocument();
      expect(
        screen.getByText(/March 2020: WHO declares pandemic/)
      ).toBeInTheDocument();
    });
  });

  test("displays NBA impact section when available", async () => {
    const mockData = {
      insights: { subtitle: "Test", highlight: "Test" },
      enhanced_analysis: {
        comprehensive_analysis: {
          nba_impact:
            "The NBA was among the first major sports leagues to suspend operations...",
        },
      },
    };

    fetch.mockResolvedValueOnce({
      ok: true,
      json: async () => mockData,
    });

    render(<CovidDashboard />);

    await waitFor(() => {
      expect(
        screen.getByText("🏀 NBA-Specific Impact Analysis")
      ).toBeInTheDocument();
      expect(
        screen.getByText(/The NBA was among the first major sports leagues/)
      ).toBeInTheDocument();
    });
  });

  test("displays COVID trends visualization when available", async () => {
    const mockData = {
      insights: { subtitle: "Test", highlight: "Test" },
      enhanced_analysis: { comprehensive_analysis: {} },
      visualization_url: "http://localhost:5000/static/plots/covid_trends.png",
    };

    fetch.mockResolvedValueOnce({
      ok: true,
      json: async () => mockData,
    });

    render(<CovidDashboard />);

    await waitFor(() => {
      expect(
        screen.getByText("📈 COVID-19 Global Trends Analysis")
      ).toBeInTheDocument();

      const image = screen.getByAlt("COVID-19 Global Trends");
      expect(image).toBeInTheDocument();
      expect(image).toHaveAttribute(
        "src",
        "http://localhost:5000/static/plots/covid_trends.png"
      );
    });
  });

  test("handles missing comprehensive analysis gracefully", async () => {
    const mockData = {
      insights: {
        subtitle: "Test subtitle",
        highlight: "Test highlight",
      },
      // No enhanced_analysis field
    };

    fetch.mockResolvedValueOnce({
      ok: true,
      json: async () => mockData,
    });

    render(<CovidDashboard />);

    await waitFor(() => {
      expect(
        screen.getByText(
          "🌍 COVID-19: Global Pandemic Impact on NBA Basketball"
        )
      ).toBeInTheDocument();
      expect(screen.getByText("Test subtitle")).toBeInTheDocument();
      expect(screen.getByText("Test highlight")).toBeInTheDocument();
    });
  });

  test("fetches COVID data from correct endpoint", async () => {
    fetch.mockResolvedValueOnce({
      ok: true,
      json: async () => ({ insights: { subtitle: "Test", highlight: "Test" } }),
    });

    render(<CovidDashboard />);

    await waitFor(() => {
      expect(fetch).toHaveBeenCalledWith("http://localhost:5000/covid/summary");
    });
  });

  test("sets loading state correctly during API call", async () => {
    let resolvePromise;
    const promise = new Promise((resolve) => {
      resolvePromise = resolve;
    });

    fetch.mockReturnValueOnce(promise);

    render(<CovidDashboard />);

    // Should show loading initially
    expect(
      screen.getByText("Loading comprehensive COVID analysis...")
    ).toBeInTheDocument();

    // Resolve the promise
    resolvePromise({
      ok: true,
      json: async () => ({ insights: { subtitle: "Test", highlight: "Test" } }),
    });

    // Loading should disappear
    await waitFor(() => {
      expect(
        screen.queryByText("Loading comprehensive COVID analysis...")
      ).not.toBeInTheDocument();
    });
  });

  test("COVID container has correct CSS class", async () => {
    fetch.mockResolvedValueOnce({
      ok: true,
      json: async () => ({ insights: { subtitle: "Test", highlight: "Test" } }),
    });

    const { container } = render(<CovidDashboard />);

    await waitFor(() => {
      const covidContainer = container.querySelector(".covid-container");
      expect(covidContainer).toBeInTheDocument();
    });
  });

  test("highlight banner displays with correct styling", async () => {
    const mockData = {
      insights: {
        subtitle: "Test subtitle",
        highlight: "Important highlight message",
      },
    };

    fetch.mockResolvedValueOnce({
      ok: true,
      json: async () => mockData,
    });

    const { container } = render(<CovidDashboard />);

    await waitFor(() => {
      const highlightBanner = container.querySelector(".highlight-banner");
      expect(highlightBanner).toBeInTheDocument();
      expect(highlightBanner).toHaveTextContent("Important highlight message");
    });
  });

  test("useEffect cleanup and dependency array", () => {
    // Test that useEffect is called correctly
    fetch.mockResolvedValueOnce({
      ok: true,
      json: async () => ({ insights: { subtitle: "Test", highlight: "Test" } }),
    });

    const { unmount } = render(<CovidDashboard />);

    expect(fetch).toHaveBeenCalledTimes(1);

    // Unmount component
    unmount();

    // Should not cause additional calls or errors
    expect(fetch).toHaveBeenCalledTimes(1);
  });

  test("error boundary for rendering errors", async () => {
    // Mock console.error to prevent error output in tests
    const consoleSpy = jest
      .spyOn(console, "error")
      .mockImplementation(() => {});

    // Create malformed data that might cause rendering errors
    const mockData = {
      insights: null, // This could cause issues if not handled
    };

    fetch.mockResolvedValueOnce({
      ok: true,
      json: async () => mockData,
    });

    render(<CovidDashboard />);

    await waitFor(() => {
      // Component should handle gracefully
      expect(
        screen.getByText(
          "🌍 COVID-19: Global Pandemic Impact on NBA Basketball"
        )
      ).toBeInTheDocument();
    });

    consoleSpy.mockRestore();
  });
});
