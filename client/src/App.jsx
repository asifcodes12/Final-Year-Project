import { NavLink, Route, Routes } from "react-router-dom";
import { BriefcaseBusiness, Compass, FileSearch, Info, Menu, X } from "lucide-react";
import { useState } from "react";
import Home from "./pages/Home";
import Analyzer from "./pages/Analyzer";
import Jobs from "./pages/Jobs";
import Match from "./pages/Match";
import About from "./pages/About";

const links = [
  { to: "/", label: "Home", icon: Compass },
  { to: "/analyze", label: "Resume Analyzer", icon: FileSearch },
  { to: "/jobs", label: "Job Matches", icon: BriefcaseBusiness },
  { to: "/about", label: "About", icon: Info },
];

export default function App() {
  const [open, setOpen] = useState(false);
  return (
    <div className="app-shell">
      <header className="topbar">
        <NavLink className="brand" to="/" onClick={() => setOpen(false)}>
          <span className="brand-mark">CM</span>
          <span>CareerMatch <b>AI</b></span>
        </NavLink>
        <button className="menu-button" onClick={() => setOpen((value) => !value)} aria-label="Toggle navigation">
          {open ? <X size={20} /> : <Menu size={20} />}
        </button>
        <nav className={open ? "nav-links open" : "nav-links"}>
          {links.map(({ to, label, icon: Icon }) => (
            <NavLink key={to} to={to} className={({ isActive }) => isActive ? "nav-link active" : "nav-link"} onClick={() => setOpen(false)}>
              <Icon size={17} /> {label}
            </NavLink>
          ))}
        </nav>
      </header>
      <main>
        <Routes>
          <Route path="/" element={<Home />} />
          <Route path="/analyze" element={<Analyzer />} />
          <Route path="/jobs" element={<Jobs />} />
          <Route path="/match" element={<Match />} />
          <Route path="/about" element={<About />} />
        </Routes>
      </main>
    </div>
  );
}
