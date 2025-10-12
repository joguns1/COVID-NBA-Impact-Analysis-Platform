import { BrowserRouter as Router, Routes, Route, Link } from "react-router-dom";
import CovidDashboard from "./pages/CovidDashboard";
import TeamDashboard from "./components/TeamDashboard";

function App() {
  return (
    <Router>
      <nav className="nav-bar">
        <Link to="/">NBA Teams</Link>
        <Link to="/covid">COVID Trends</Link>
      </nav>
      <Routes>
        <Route path="/" element={<TeamDashboard />} />
        <Route path="/covid" element={<CovidDashboard />} />
      </Routes>
    </Router>
  );
}

export default App;
