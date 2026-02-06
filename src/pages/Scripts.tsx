import { useState } from "react";
import { Link } from "react-router-dom";
import AppLayout from "@/components/AppLayout";
import {
  FileText,
  Copy,
  Sparkles,
  Clock,
  Mic,
  ChevronDown,
  ChevronUp,
  ArrowRight,
} from "lucide-react";
import { scriptTemplates, categories } from "@/data/skincare";

const Scripts = () => {
  const [activeCategory, setActiveCategory] = useState("All");
  const [expandedScript, setExpandedScript] = useState<string | null>(null);

  const filteredScripts = scriptTemplates.filter(
    (script) =>
      activeCategory === "All" || script.category === activeCategory
  );

  const handleCopy = (script: typeof scriptTemplates[0]) => {
    const fullScript = `${script.hook}\n\n${script.body}\n\n${script.cta}`;
    navigator.clipboard.writeText(fullScript);
  };

  return (
    <AppLayout
      title="Scripts"
      subtitle="Ready-to-use scripts for your men's skincare videos."
    >
      {/* Categories */}
      <div className="flex items-center gap-2 overflow-x-auto scrollbar-thin pb-2 mb-6">
        {categories.map((cat) => (
          <button
            key={cat}
            onClick={() => setActiveCategory(cat)}
            className={`px-3 py-1.5 rounded-full text-sm font-medium whitespace-nowrap border transition-all ${
              activeCategory === cat
                ? "border-primary/50 bg-primary/10 text-primary"
                : "border-border bg-secondary/60 text-muted-foreground hover:text-foreground hover:bg-secondary"
            }`}
          >
            {cat}
          </button>
        ))}
      </div>

      {/* Scripts List */}
      <div className="space-y-4">
        {filteredScripts.map((script) => {
          const isExpanded = expandedScript === script.id;

          return (
            <div key={script.id} className="glass-card-hover overflow-hidden">
              {/* Header */}
              <button
                onClick={() =>
                  setExpandedScript(isExpanded ? null : script.id)
                }
                className="w-full flex items-center justify-between p-5 text-left"
              >
                <div className="flex items-center gap-4 min-w-0">
                  <div className="w-10 h-10 rounded-lg bg-primary/10 flex items-center justify-center flex-shrink-0">
                    <FileText className="w-5 h-5 text-primary" />
                  </div>
                  <div className="min-w-0">
                    <h3 className="text-sm font-semibold text-foreground truncate">
                      {script.title}
                    </h3>
                    <div className="flex items-center gap-3 mt-1 text-xs text-muted-foreground">
                      <span className="inline-flex items-center gap-1">
                        <Clock className="w-3 h-3" /> {script.estimatedDuration}
                      </span>
                      <span className="inline-flex items-center gap-1">
                        <Mic className="w-3 h-3" /> {script.tone}
                      </span>
                      <span className="px-2 py-0.5 rounded-full bg-secondary border border-border">
                        {script.category}
                      </span>
                    </div>
                  </div>
                </div>
                {isExpanded ? (
                  <ChevronUp className="w-4 h-4 text-muted-foreground flex-shrink-0" />
                ) : (
                  <ChevronDown className="w-4 h-4 text-muted-foreground flex-shrink-0" />
                )}
              </button>

              {/* Expanded Content */}
              {isExpanded && (
                <div className="px-5 pb-5 border-t border-border pt-4">
                  {/* Hook */}
                  <div className="mb-4">
                    <div className="flex items-center gap-2 mb-2">
                      <span className="text-[10px] uppercase tracking-wider font-semibold text-primary bg-primary/10 px-2 py-0.5 rounded">
                        Hook
                      </span>
                    </div>
                    <p className="text-sm text-foreground/90 italic bg-secondary/60 rounded-lg p-3 border border-border">
                      "{script.hook}"
                    </p>
                  </div>

                  {/* Body */}
                  <div className="mb-4">
                    <div className="flex items-center gap-2 mb-2">
                      <span className="text-[10px] uppercase tracking-wider font-semibold text-emerald-400 bg-emerald-400/10 px-2 py-0.5 rounded">
                        Body
                      </span>
                    </div>
                    <p className="text-sm text-foreground/80 bg-secondary/60 rounded-lg p-3 border border-border whitespace-pre-line">
                      {script.body}
                    </p>
                  </div>

                  {/* CTA */}
                  <div className="mb-5">
                    <div className="flex items-center gap-2 mb-2">
                      <span className="text-[10px] uppercase tracking-wider font-semibold text-amber-400 bg-amber-400/10 px-2 py-0.5 rounded">
                        Call to Action
                      </span>
                    </div>
                    <p className="text-sm text-foreground/90 italic bg-secondary/60 rounded-lg p-3 border border-border">
                      "{script.cta}"
                    </p>
                  </div>

                  {/* Actions */}
                  <div className="flex items-center gap-3">
                    <button
                      onClick={() => handleCopy(script)}
                      className="inline-flex items-center gap-2 px-4 py-2 rounded-lg bg-secondary border border-border text-sm font-medium text-foreground hover:bg-secondary/80 transition-colors"
                    >
                      <Copy className="w-3.5 h-3.5" />
                      Copy Script
                    </button>
                    <Link
                      to={`/generate?topic=${encodeURIComponent(script.title)}`}
                      className="inline-flex items-center gap-2 px-4 py-2 rounded-lg gradient-primary text-white text-sm font-semibold hover:opacity-90 transition-opacity"
                    >
                      <Sparkles className="w-3.5 h-3.5" />
                      Generate Video
                      <ArrowRight className="w-3.5 h-3.5" />
                    </Link>
                  </div>
                </div>
              )}
            </div>
          );
        })}
      </div>

      {filteredScripts.length === 0 && (
        <div className="text-center py-16">
          <div className="w-14 h-14 rounded-2xl bg-secondary mx-auto flex items-center justify-center mb-4">
            <FileText className="w-7 h-7 text-muted-foreground" />
          </div>
          <p className="text-foreground font-semibold mb-1">No scripts found</p>
          <p className="text-sm text-muted-foreground">
            Try selecting a different category.
          </p>
        </div>
      )}
    </AppLayout>
  );
};

export default Scripts;
