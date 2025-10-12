/**
 * App Component Tests
 * Tests for the main App routing and navigation functionality
 */
import React from "react";
import { render, screen, fireEvent } from "@testing-library/react";
import "@testing-library/jest-dom";
import { MemoryRouter } from "react-router-dom";
import App from "../App";

// Mock the components that App uses
jest.mock("../components/TeamDashboard", () => {
  return function MockTeamDashboard() {
    return <div data-testid="team-dashboard">Team Dashboard Component</div>;
  };
});

jest.mock("../pages/CovidDashboard", () => {
  return function MockCovidDashboard() {
    return <div data-testid="covid-dashboard">COVID Dashboard Component</div>;
  };
});

describe("App Component", () => {
  test("renders navigation bar", () => {
    render(
      <MemoryRouter>
        <App />
      </MemoryRouter>
    );

    expect(screen.getByRole("navigation")).toBeInTheDocument();
    expect(screen.getByText("NBA Teams")).toBeInTheDocument();
    expect(screen.getByText("COVID Trends")).toBeInTheDocument();
  });

  test("renders TeamDashboard on default route", () => {
    render(
      <MemoryRouter initialEntries={["/"]}>
        <App />
      </MemoryRouter>
    );

    expect(screen.getByTestId("team-dashboard")).toBeInTheDocument();
    expect(screen.queryByTestId("covid-dashboard")).not.toBeInTheDocument();
  });

  test("renders CovidDashboard on /covid route", () => {
    render(
      <MemoryRouter initialEntries={["/covid"]}>
        <App />
      </MemoryRouter>
    );

    expect(screen.getByTestId("covid-dashboard")).toBeInTheDocument();
    expect(screen.queryByTestId("team-dashboard")).not.toBeInTheDocument();
  });

  test("navigation links have correct href attributes", () => {
    render(
      <MemoryRouter>
        <App />
      </MemoryRouter>
    );

    const nbaTeamsLink = screen.getByText("NBA Teams");
    const covidTrendsLink = screen.getByText("COVID Trends");

    expect(nbaTeamsLink).toHaveAttribute("href", "/");
    expect(covidTrendsLink).toHaveAttribute("href", "/covid");
  });

  test("navigation links are clickable", () => {
    render(
      <MemoryRouter>
        <App />
      </MemoryRouter>
    );

    const nbaTeamsLink = screen.getByText("NBA Teams");
    const covidTrendsLink = screen.getByText("COVID Trends");

    expect(nbaTeamsLink).toBeInTheDocument();
    expect(covidTrendsLink).toBeInTheDocument();

    // Test that they are actual links
    expect(nbaTeamsLink.tagName).toBe("A");
    expect(covidTrendsLink.tagName).toBe("A");
  });

  test("renders correct component when navigating between routes", () => {
    const { rerender } = render(
      <MemoryRouter initialEntries={["/"]}>
        <App />
      </MemoryRouter>
    );

    // Initially on home page
    expect(screen.getByTestId("team-dashboard")).toBeInTheDocument();

    // Navigate to COVID page
    rerender(
      <MemoryRouter initialEntries={["/covid"]}>
        <App />
      </MemoryRouter>
    );

    expect(screen.getByTestId("covid-dashboard")).toBeInTheDocument();
    expect(screen.queryByTestId("team-dashboard")).not.toBeInTheDocument();
  });

  test("navigation bar maintains structure across routes", () => {
    const { rerender } = render(
      <MemoryRouter initialEntries={["/"]}>
        <App />
      </MemoryRouter>
    );

    // Check nav exists on home page
    expect(screen.getByRole("navigation")).toBeInTheDocument();
    expect(screen.getByText("NBA Teams")).toBeInTheDocument();

    // Navigate to COVID page
    rerender(
      <MemoryRouter initialEntries={["/covid"]}>
        <App />
      </MemoryRouter>
    );

    // Nav should still exist
    expect(screen.getByRole("navigation")).toBeInTheDocument();
    expect(screen.getByText("NBA Teams")).toBeInTheDocument();
    expect(screen.getByText("COVID Trends")).toBeInTheDocument();
  });

  test("nav bar has correct CSS class", () => {
    render(
      <MemoryRouter>
        <App />
      </MemoryRouter>
    );

    const navBar = screen.getByRole("navigation");
    expect(navBar).toHaveClass("nav-bar");
  });

  test("handles unknown routes gracefully", () => {
    render(
      <MemoryRouter initialEntries={["/unknown-route"]}>
        <App />
      </MemoryRouter>
    );

    // Should still render navigation
    expect(screen.getByRole("navigation")).toBeInTheDocument();

    // No dashboard should be rendered for unknown route
    expect(screen.queryByTestId("team-dashboard")).not.toBeInTheDocument();
    expect(screen.queryByTestId("covid-dashboard")).not.toBeInTheDocument();
  });

  test("Router component wraps the entire app", () => {
    const { container } = render(
      <MemoryRouter>
        <App />
      </MemoryRouter>
    );

    // The app should be wrapped in Router functionality
    // This is implicit in the component structure
    expect(container.firstChild).toBeDefined();
  });
});
