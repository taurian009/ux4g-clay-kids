/* Demo helper: ?theme=clay or ?theme=light sets data-theme on <html>. UX4G themes must sit on <html>. */
document.documentElement.setAttribute("data-theme", new URLSearchParams(location.search).get("theme") || "light");
