/**
 * Utility and Helper Functions Tests
 * Tests for configuration, constants, and utility functions
 */
import "@testing-library/jest-dom";

// Import the config
import API_BASE_URL from "../config";

describe("Configuration Tests", () => {
  test("API_BASE_URL is defined and valid", () => {
    expect(API_BASE_URL).toBeDefined();
    expect(typeof API_BASE_URL).toBe("string");
    expect(API_BASE_URL).toMatch(/^https?:\/\//);
  });

  test("API_BASE_URL points to correct localhost", () => {
    expect(API_BASE_URL).toBe("http://localhost:5000");
  });

  test("API_BASE_URL does not have trailing slash", () => {
    expect(API_BASE_URL).not.toMatch(/\/$/);
  });
});

describe("Team Data Constants", () => {
  // NBA teams data that would be used in components
  const nbaTeams = [
    { abbr: "ATL", name: "Atlanta Hawks" },
    { abbr: "BOS", name: "Boston Celtics" },
    { abbr: "BKN", name: "Brooklyn Nets" },
    { abbr: "CHA", name: "Charlotte Hornets" },
    { abbr: "CHI", name: "Chicago Bulls" },
    { abbr: "CLE", name: "Cleveland Cavaliers" },
    { abbr: "DAL", name: "Dallas Mavericks" },
    { abbr: "DEN", name: "Denver Nuggets" },
    { abbr: "DET", name: "Detroit Pistons" },
    { abbr: "GSW", name: "Golden State Warriors" },
    { abbr: "HOU", name: "Houston Rockets" },
    { abbr: "IND", name: "Indiana Pacers" },
    { abbr: "LAC", name: "LA Clippers" },
    { abbr: "LAL", name: "Los Angeles Lakers" },
    { abbr: "MEM", name: "Memphis Grizzlies" },
    { abbr: "MIA", name: "Miami Heat" },
    { abbr: "MIL", name: "Milwaukee Bucks" },
    { abbr: "MIN", name: "Minnesota Timberwolves" },
    { abbr: "NOP", name: "New Orleans Pelicans" },
    { abbr: "NYK", name: "New York Knicks" },
    { abbr: "OKC", name: "Oklahoma City Thunder" },
    { abbr: "ORL", name: "Orlando Magic" },
    { abbr: "PHI", name: "Philadelphia 76ers" },
    { abbr: "PHX", name: "Phoenix Suns" },
    { abbr: "POR", name: "Portland Trail Blazers" },
    { abbr: "SAC", name: "Sacramento Kings" },
    { abbr: "SAS", name: "San Antonio Spurs" },
    { abbr: "TOR", name: "Toronto Raptors" },
    { abbr: "UTA", name: "Utah Jazz" },
    { abbr: "WAS", name: "Washington Wizards" },
  ];

  test("has correct number of NBA teams", () => {
    expect(nbaTeams).toHaveLength(30);
  });

  test("all teams have required properties", () => {
    nbaTeams.forEach((team) => {
      expect(team).toHaveProperty("abbr");
      expect(team).toHaveProperty("name");
      expect(typeof team.abbr).toBe("string");
      expect(typeof team.name).toBe("string");
      expect(team.abbr.length).toBeGreaterThan(0);
      expect(team.name.length).toBeGreaterThan(0);
    });
  });

  test("team abbreviations are unique", () => {
    const abbreviations = nbaTeams.map((team) => team.abbr);
    const uniqueAbbreviations = [...new Set(abbreviations)];
    expect(uniqueAbbreviations).toHaveLength(abbreviations.length);
  });

  test("team names are unique", () => {
    const names = nbaTeams.map((team) => team.name);
    const uniqueNames = [...new Set(names)];
    expect(uniqueNames).toHaveLength(names.length);
  });

  test("specific team mappings are correct", () => {
    const lakers = nbaTeams.find((team) => team.abbr === "LAL");
    expect(lakers).toBeDefined();
    expect(lakers.name).toBe("Los Angeles Lakers");

    const celtics = nbaTeams.find((team) => team.abbr === "BOS");
    expect(celtics).toBeDefined();
    expect(celtics.name).toBe("Boston Celtics");

    const warriors = nbaTeams.find((team) => team.abbr === "GSW");
    expect(warriors).toBeDefined();
    expect(warriors.name).toBe("Golden State Warriors");
  });
});

describe("Utility Functions", () => {
  // Mock utility functions that might exist
  const getESPNLogoCode = (teamAbbr) => {
    const specialMappings = {
      NOP: "no", // New Orleans Pelicans -> no
      GSW: "gs", // Golden State Warriors -> gs
    };
    return specialMappings[teamAbbr] || teamAbbr.toLowerCase();
  };

  const buildLogoUrl = (teamAbbr) => {
    const logoCode = getESPNLogoCode(teamAbbr);
    return `https://a.espncdn.com/i/teamlogos/nba/500/${logoCode}.png`;
  };

  const isValidTeamAbbreviation = (abbr) => {
    const validAbbreviations = [
      "ATL",
      "BOS",
      "BKN",
      "CHA",
      "CHI",
      "CLE",
      "DAL",
      "DEN",
      "DET",
      "GSW",
      "HOU",
      "IND",
      "LAC",
      "LAL",
      "MEM",
      "MIA",
      "MIL",
      "MIN",
      "NOP",
      "NYK",
      "OKC",
      "ORL",
      "PHI",
      "PHX",
      "POR",
      "SAC",
      "SAS",
      "TOR",
      "UTA",
      "WAS",
    ];
    return validAbbreviations.includes(abbr);
  };

  test("getESPNLogoCode handles special mappings", () => {
    expect(getESPNLogoCode("NOP")).toBe("no");
    expect(getESPNLogoCode("GSW")).toBe("gs");
    expect(getESPNLogoCode("LAL")).toBe("lal");
    expect(getESPNLogoCode("BOS")).toBe("bos");
  });

  test("buildLogoUrl generates correct URLs", () => {
    const lakersUrl = buildLogoUrl("LAL");
    expect(lakersUrl).toBe("https://a.espncdn.com/i/teamlogos/nba/500/lal.png");

    const pelicanUrl = buildLogoUrl("NOP");
    expect(pelicanUrl).toBe("https://a.espncdn.com/i/teamlogos/nba/500/no.png");

    const warriorsUrl = buildLogoUrl("GSW");
    expect(warriorsUrl).toBe(
      "https://a.espncdn.com/i/teamlogos/nba/500/gs.png"
    );
  });

  test("isValidTeamAbbreviation validates correctly", () => {
    expect(isValidTeamAbbreviation("LAL")).toBe(true);
    expect(isValidTeamAbbreviation("BOS")).toBe(true);
    expect(isValidTeamAbbreviation("GSW")).toBe(true);
    expect(isValidTeamAbbreviation("INVALID")).toBe(false);
    expect(isValidTeamAbbreviation("")).toBe(false);
    expect(isValidTeamAbbreviation(null)).toBe(false);
  });

  test("logo URL fallbacks work correctly", () => {
    const getFallbackLogoUrl = (teamAbbr) => {
      return `https://cdn.nba.com/logos/nba/${teamAbbr}/global/L/logo.svg`;
    };

    const lakersBackup = getFallbackLogoUrl("LAL");
    expect(lakersBackup).toContain("LAL");
    expect(lakersBackup).toContain("cdn.nba.com");
  });

  test("API endpoint builders work correctly", () => {
    const buildTeamEndpoint = (teamAbbr) => {
      return `${API_BASE_URL}/combined/${teamAbbr}`;
    };

    const buildCovidEndpoint = () => {
      return `${API_BASE_URL}/covid/summary`;
    };

    expect(buildTeamEndpoint("LAL")).toBe("http://localhost:5000/combined/LAL");
    expect(buildCovidEndpoint()).toBe("http://localhost:5000/covid/summary");
  });
});

describe("Data Validation Helpers", () => {
  const validateTeamData = (data) => {
    if (!data || typeof data !== "object") return false;
    if (!data.team || !data.team.full_name) return false;
    if (!data.summary || typeof data.summary !== "string") return false;
    return true;
  };

  const validateCovidData = (data) => {
    if (!data || typeof data !== "object") return false;
    if (!data.insights) return false;
    return true;
  };

  test("validateTeamData works correctly", () => {
    const validData = {
      team: { full_name: "Los Angeles Lakers" },
      summary: "Team performed well",
      chart_team_url: "chart.png",
    };
    expect(validateTeamData(validData)).toBe(true);

    const invalidData1 = null;
    expect(validateTeamData(invalidData1)).toBe(false);

    const invalidData2 = { team: {}, summary: "test" };
    expect(validateTeamData(invalidData2)).toBe(false);

    const invalidData3 = { team: { full_name: "Lakers" } };
    expect(validateTeamData(invalidData3)).toBe(false);
  });

  test("validateCovidData works correctly", () => {
    const validData = {
      insights: { subtitle: "test", highlight: "test" },
    };
    expect(validateCovidData(validData)).toBe(true);

    const invalidData1 = null;
    expect(validateCovidData(invalidData1)).toBe(false);

    const invalidData2 = {};
    expect(validateCovidData(invalidData2)).toBe(false);
  });
});

describe("Error Handling Utilities", () => {
  const handleApiError = (error) => {
    if (error.name === "TypeError" && error.message.includes("fetch")) {
      return "Network error. Please check your connection.";
    }
    if (error.message.includes("404")) {
      return "Data not found.";
    }
    if (error.message.includes("500")) {
      return "Server error. Please try again later.";
    }
    return "An unexpected error occurred.";
  };

  test("handleApiError categorizes errors correctly", () => {
    const networkError = new TypeError("Failed to fetch");
    expect(handleApiError(networkError)).toContain("Network error");

    const notFoundError = new Error("404 Not Found");
    expect(handleApiError(notFoundError)).toBe("Data not found.");

    const serverError = new Error("500 Internal Server Error");
    expect(handleApiError(serverError)).toContain("Server error");

    const unknownError = new Error("Unknown error");
    expect(handleApiError(unknownError)).toBe("An unexpected error occurred.");
  });
});

describe("Performance Utilities", () => {
  const debounce = (func, wait) => {
    let timeout;
    return function executedFunction(...args) {
      const later = () => {
        clearTimeout(timeout);
        func(...args);
      };
      clearTimeout(timeout);
      timeout = setTimeout(later, wait);
    };
  };

  test("debounce function works correctly", (done) => {
    let callCount = 0;
    const debouncedFn = debounce(() => {
      callCount++;
    }, 100);

    // Call multiple times quickly
    debouncedFn();
    debouncedFn();
    debouncedFn();

    // Should only execute once after delay
    setTimeout(() => {
      expect(callCount).toBe(1);
      done();
    }, 150);
  });
});
