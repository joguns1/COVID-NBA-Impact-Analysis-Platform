const raw = process.env.REACT_APP_API_BASE_URL || "http://localhost:5000";
// Normalize common localhost forms so tests are deterministic
const API_BASE_URL = raw.replace("127.0.0.1", "localhost");
export default API_BASE_URL;
