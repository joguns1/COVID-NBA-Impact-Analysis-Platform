const React = require("react");

// RouterContext-backed mock so that Link clicks update the current pathname
// and Routes re-render during tests. This is intentionally minimal and only
// implements the API surface the test-suite uses.

const RouterContext = React.createContext(null);

function MemoryRouter({ children, initialEntries, initialIndex }) {
  const idx = typeof initialIndex === "number" ? initialIndex : 0;
  const initial =
    Array.isArray(initialEntries) && initialEntries.length
      ? initialEntries[idx] || initialEntries[0]
      : "/";
  const [pathname, setPathname] = React.useState(initial);
  // If the test rerenders MemoryRouter with different initialEntries/initialIndex,
  // reflect that change in our internal state so tests that call rerender work.
  React.useEffect(() => {
    setPathname(initial);
  }, [initialEntries, initialIndex]);
  const navigate = (to) => setPathname(to);
  return React.createElement(
    RouterContext.Provider,
    { value: { pathname, navigate } },
    children
  );
}

function BrowserRouter({ children }) {
  // If wrapped by a MemoryRouter (RouterContext present) just render children
  const ctx = React.useContext(RouterContext);
  if (ctx) return React.createElement(React.Fragment, null, children);

  // Otherwise provide local router state
  const [pathname, setPathname] = React.useState("/");
  const navigate = (to) => setPathname(to);
  return React.createElement(
    RouterContext.Provider,
    { value: { pathname, navigate } },
    children
  );
}

function Routes({ children }) {
  const ctx = React.useContext(RouterContext) || { pathname: "/" };
  const childArray = React.Children.toArray(children);
  for (const child of childArray) {
    const path = child.props && child.props.path;
    const element = child.props && child.props.element;
    if (!path) continue;
    if (path === ctx.pathname || path === "*") return element || null;
  }
  return null;
}

function Route() {
  return null;
}

function Link({ children, to, ...rest }) {
  const ctx = React.useContext(RouterContext) || { navigate: () => {} };
  const handleClick = (e) => {
    if (e && e.preventDefault) e.preventDefault();
    ctx.navigate(to);
  };
  return React.createElement(
    "a",
    { href: to, onClick: handleClick, ...rest },
    children
  );
}

function useNavigate() {
  const ctx = React.useContext(RouterContext) || { navigate: () => {} };
  return ctx.navigate;
}

function useLocation() {
  const ctx = React.useContext(RouterContext) || { pathname: "/" };
  return { pathname: ctx.pathname };
}

module.exports = {
  __esModule: true,
  MemoryRouter,
  BrowserRouter,
  Routes,
  Route,
  Link,
  useNavigate,
  useLocation,
};
