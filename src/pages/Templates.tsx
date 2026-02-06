import { useState } from "react";
import { Link } from "react-router-dom";
import AppLayout from "@/components/AppLayout";
import {
  LayoutTemplate,
  Clock,
  Video,
  Sparkles,
  ArrowRight,
  Play,
  ChevronDown,
  ChevronUp,
  ListChecks,
} from "lucide-react";
import { videoTemplates, categories } from "@/data/skincare";

const Templates = () => {
  const [activeCategory, setActiveCategory] = useState("All");
  const [expandedTemplate, setExpandedTemplate] = useState<string | null>(null);

  const filteredTemplates = videoTemplates.filter(
    (template) =>
      activeCategory === "All" || template.category === activeCategory
  );

  return (
    <AppLayout
      title="Templates"
      subtitle="Pre-built video formats to jumpstart your content."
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

      {/* Templates Grid */}
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-5">
        {filteredTemplates.map((template) => {
          const isExpanded = expandedTemplate === template.id;

          return (
            <div key={template.id} className="glass-card-hover overflow-hidden flex flex-col">
              {/* Thumbnail */}
              <div className="relative aspect-video overflow-hidden">
                <img
                  src={template.thumbnail}
                  alt={template.title}
                  className="w-full h-full object-cover"
                />
                <div className="absolute inset-0 bg-gradient-to-t from-black/60 via-transparent to-transparent" />
                <div className="absolute bottom-3 left-3 right-3">
                  <span className="inline-flex items-center gap-1 text-xs text-white/80 bg-black/40 backdrop-blur-sm px-2 py-1 rounded-full">
                    <Video className="w-3 h-3" /> {template.style}
                  </span>
                </div>
                <div className="absolute top-3 right-3">
                  <span className="inline-flex items-center gap-1 text-xs text-white bg-black/40 backdrop-blur-sm px-2 py-1 rounded-full">
                    <Clock className="w-3 h-3" /> {template.duration}
                  </span>
                </div>
              </div>

              {/* Info */}
              <div className="p-5 flex flex-col flex-1">
                <span className="text-[10px] uppercase tracking-wider font-semibold text-primary mb-2">
                  {template.category}
                </span>
                <h3 className="text-base font-bold text-foreground mb-1">
                  {template.title}
                </h3>
                <p className="text-sm text-muted-foreground mb-4">
                  {template.description}
                </p>

                {/* Sample Hooks */}
                <button
                  onClick={() =>
                    setExpandedTemplate(isExpanded ? null : template.id)
                  }
                  className="flex items-center gap-1.5 text-xs text-muted-foreground hover:text-foreground mb-3 transition-colors"
                >
                  {isExpanded ? (
                    <ChevronUp className="w-3 h-3" />
                  ) : (
                    <ChevronDown className="w-3 h-3" />
                  )}
                  {isExpanded ? "Hide details" : "View hooks & outline"}
                </button>

                {isExpanded && (
                  <div className="space-y-3 mb-4">
                    {/* Hooks */}
                    <div>
                      <p className="text-[10px] uppercase tracking-wider text-muted-foreground font-semibold mb-1.5">
                        Sample Hooks
                      </p>
                      <div className="space-y-1.5">
                        {template.hooks.map((hook, i) => (
                          <p
                            key={i}
                            className="text-xs text-foreground/80 bg-secondary/60 rounded-lg px-3 py-2 border border-border italic"
                          >
                            "{hook}"
                          </p>
                        ))}
                      </div>
                    </div>

                    {/* Script Outline */}
                    <div>
                      <p className="text-[10px] uppercase tracking-wider text-muted-foreground font-semibold mb-1.5">
                        Script Outline
                      </p>
                      <div className="space-y-1">
                        {template.scriptOutline.map((step, i) => (
                          <div
                            key={i}
                            className="flex items-center gap-2 text-xs text-foreground/70"
                          >
                            <ListChecks className="w-3 h-3 text-primary flex-shrink-0" />
                            {step}
                          </div>
                        ))}
                      </div>
                    </div>
                  </div>
                )}

                {/* Action */}
                <div className="mt-auto">
                  <Link
                    to={`/generate?topic=${encodeURIComponent(template.title)}`}
                    className="flex items-center justify-center gap-2 w-full gradient-primary text-white rounded-lg px-4 py-2.5 text-sm font-semibold hover:opacity-90 transition-opacity"
                  >
                    <Sparkles className="w-4 h-4" />
                    Use Template
                    <ArrowRight className="w-3.5 h-3.5" />
                  </Link>
                </div>
              </div>
            </div>
          );
        })}
      </div>

      {filteredTemplates.length === 0 && (
        <div className="text-center py-16">
          <div className="w-14 h-14 rounded-2xl bg-secondary mx-auto flex items-center justify-center mb-4">
            <LayoutTemplate className="w-7 h-7 text-muted-foreground" />
          </div>
          <p className="text-foreground font-semibold mb-1">No templates found</p>
          <p className="text-sm text-muted-foreground">
            Try selecting a different category.
          </p>
        </div>
      )}
    </AppLayout>
  );
};

export default Templates;
