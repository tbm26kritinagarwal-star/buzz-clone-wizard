import { Link, useLocation } from "react-router-dom";
import {
  LayoutDashboard,
  Sparkles,
  Library,
  FileText,
  LayoutTemplate,
  Settings,
  Zap,
} from "lucide-react";

const navItems = [
  { path: "/", label: "Dashboard", icon: LayoutDashboard },
  { path: "/generate", label: "Generate Video", icon: Sparkles },
  { path: "/library", label: "Content Library", icon: Library },
  { path: "/scripts", label: "Scripts", icon: FileText },
  { path: "/templates", label: "Templates", icon: LayoutTemplate },
  { path: "/settings", label: "Settings", icon: Settings },
];

const AppSidebar = () => {
  const location = useLocation();

  return (
    <aside className="fixed left-0 top-0 h-screen w-64 bg-sidebar border-r border-sidebar-border flex flex-col z-50">
      {/* Logo */}
      <div className="p-6 border-b border-sidebar-border">
        <Link to="/" className="flex items-center gap-2.5">
          <div className="w-9 h-9 rounded-lg gradient-primary flex items-center justify-center">
            <Zap className="w-5 h-5 text-white" />
          </div>
          <div>
            <h1 className="text-lg font-bold text-white tracking-tight">GlowUp</h1>
            <p className="text-[10px] text-muted-foreground uppercase tracking-widest">UGC Studio</p>
          </div>
        </Link>
      </div>

      {/* Navigation */}
      <nav className="flex-1 p-4 space-y-1 overflow-y-auto scrollbar-thin">
        {navItems.map((item) => {
          const isActive = location.pathname === item.path;
          const Icon = item.icon;

          return (
            <Link
              key={item.path}
              to={item.path}
              className={`flex items-center gap-3 px-3 py-2.5 rounded-lg text-sm font-medium transition-all duration-200 group ${
                isActive
                  ? "bg-primary/15 text-primary border border-primary/20"
                  : "text-sidebar-foreground hover:text-white hover:bg-sidebar-accent"
              }`}
            >
              <Icon
                className={`w-4.5 h-4.5 ${
                  isActive ? "text-primary" : "text-muted-foreground group-hover:text-white"
                }`}
                size={18}
              />
              {item.label}
              {item.path === "/generate" && (
                <span className="ml-auto text-[10px] font-semibold uppercase tracking-wider gradient-primary text-white px-2 py-0.5 rounded-full">
                  AI
                </span>
              )}
            </Link>
          );
        })}
      </nav>

      {/* Bottom section */}
      <div className="p-4 border-t border-sidebar-border">
        <div className="glass-card p-3 rounded-lg">
          <div className="flex items-center justify-between mb-2">
            <span className="text-xs text-muted-foreground">Videos Generated</span>
            <span className="text-xs font-semibold text-primary">14/50</span>
          </div>
          <div className="w-full bg-muted rounded-full h-1.5">
            <div className="gradient-primary h-1.5 rounded-full" style={{ width: "28%" }} />
          </div>
          <p className="text-[10px] text-muted-foreground mt-2">Free plan — 36 remaining</p>
        </div>
      </div>
    </aside>
  );
};

export default AppSidebar;
