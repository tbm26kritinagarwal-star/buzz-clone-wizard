import { useState } from "react";
import { Link } from "react-router-dom";
import AppLayout from "@/components/AppLayout";
import {
  Play,
  Eye,
  Heart,
  Clock,
  Loader2,
  CheckCircle2,
  Filter,
  Grid3X3,
  List,
  MoreVertical,
  Download,
  Trash2,
  Copy,
  Sparkles,
} from "lucide-react";
import { generatedVideos, categories } from "@/data/skincare";

const ContentLibrary = () => {
  const [activeCategory, setActiveCategory] = useState("All");
  const [viewMode, setViewMode] = useState<"grid" | "list">("grid");
  const [statusFilter, setStatusFilter] = useState("all");

  const filteredVideos = generatedVideos.filter((video) => {
    const categoryMatch =
      activeCategory === "All" || video.category === activeCategory;
    const statusMatch = statusFilter === "all" || video.status === statusFilter;
    return categoryMatch && statusMatch;
  });

  const statusCounts = {
    all: generatedVideos.length,
    generating: generatedVideos.filter((v) => v.status === "generating").length,
    ready: generatedVideos.filter((v) => v.status === "ready").length,
    published: generatedVideos.filter((v) => v.status === "published").length,
  };

  return (
    <AppLayout
      title="Content Library"
      subtitle={`${generatedVideos.length} videos in your library`}
    >
      {/* Filters Bar */}
      <div className="flex flex-col sm:flex-row items-start sm:items-center justify-between gap-4 mb-6">
        <div className="flex items-center gap-2 overflow-x-auto scrollbar-thin pb-1">
          {(["all", "generating", "ready", "published"] as const).map((status) => (
            <button
              key={status}
              onClick={() => setStatusFilter(status)}
              className={`inline-flex items-center gap-1.5 px-3 py-1.5 rounded-full text-sm font-medium whitespace-nowrap border transition-all ${
                statusFilter === status
                  ? "border-primary/50 bg-primary/10 text-primary"
                  : "border-border bg-secondary text-muted-foreground hover:text-foreground"
              }`}
            >
              {status === "generating" && <Loader2 className="w-3 h-3" />}
              {status === "ready" && <CheckCircle2 className="w-3 h-3" />}
              {status === "published" && <Eye className="w-3 h-3" />}
              {status === "all" && <Filter className="w-3 h-3" />}
              {status.charAt(0).toUpperCase() + status.slice(1)}
              <span className="text-xs opacity-60">({statusCounts[status]})</span>
            </button>
          ))}
        </div>

        <div className="flex items-center gap-2">
          <button
            onClick={() => setViewMode("grid")}
            className={`p-2 rounded-lg transition-colors ${
              viewMode === "grid"
                ? "bg-primary/10 text-primary"
                : "text-muted-foreground hover:text-foreground"
            }`}
          >
            <Grid3X3 className="w-4 h-4" />
          </button>
          <button
            onClick={() => setViewMode("list")}
            className={`p-2 rounded-lg transition-colors ${
              viewMode === "list"
                ? "bg-primary/10 text-primary"
                : "text-muted-foreground hover:text-foreground"
            }`}
          >
            <List className="w-4 h-4" />
          </button>
        </div>
      </div>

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

      {/* Grid View */}
      {viewMode === "grid" && (
        <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-4">
          {filteredVideos.map((video) => (
            <div key={video.id} className="glass-card-hover group overflow-hidden">
              <div className="relative aspect-video overflow-hidden">
                <img
                  src={video.thumbnail}
                  alt={video.title}
                  className="w-full h-full object-cover transition-transform duration-500 group-hover:scale-105"
                />
                <div className="absolute inset-0 bg-black/40 opacity-0 group-hover:opacity-100 transition-opacity flex items-center justify-center gap-3">
                  <button className="w-10 h-10 rounded-full bg-white/20 backdrop-blur-sm flex items-center justify-center hover:bg-white/30 transition-colors">
                    <Play className="w-5 h-5 text-white ml-0.5" />
                  </button>
                  <button className="w-10 h-10 rounded-full bg-white/20 backdrop-blur-sm flex items-center justify-center hover:bg-white/30 transition-colors">
                    <Download className="w-4 h-4 text-white" />
                  </button>
                </div>
                <div className="absolute bottom-2 right-2 bg-black/70 text-white text-xs px-2 py-0.5 rounded">
                  {video.duration}
                </div>
                <div className="absolute top-2 left-2">
                  {video.status === "generating" && (
                    <span className="inline-flex items-center gap-1 status-generating text-xs px-2 py-0.5 rounded-full border">
                      <Loader2 className="w-3 h-3 animate-spin" /> Generating
                    </span>
                  )}
                  {video.status === "ready" && (
                    <span className="inline-flex items-center gap-1 status-ready text-xs px-2 py-0.5 rounded-full border">
                      <CheckCircle2 className="w-3 h-3" /> Ready
                    </span>
                  )}
                  {video.status === "published" && (
                    <span className="inline-flex items-center gap-1 status-published text-xs px-2 py-0.5 rounded-full border">
                      <Eye className="w-3 h-3" /> Published
                    </span>
                  )}
                </div>
              </div>

              <div className="p-4">
                <div className="flex items-start justify-between gap-2">
                  <h4 className="text-sm font-semibold text-foreground truncate">
                    {video.title}
                  </h4>
                  <button className="p-1 rounded hover:bg-secondary transition-colors flex-shrink-0">
                    <MoreVertical className="w-3.5 h-3.5 text-muted-foreground" />
                  </button>
                </div>
                <p className="text-xs text-muted-foreground mt-1">{video.category} · {video.style}</p>
                <div className="flex items-center gap-3 mt-3 text-xs text-muted-foreground">
                  <span className="flex items-center gap-1">
                    <Clock className="w-3 h-3" /> {video.createdAt}
                  </span>
                  {video.views > 0 && (
                    <span className="flex items-center gap-1">
                      <Eye className="w-3 h-3" /> {video.views.toLocaleString()}
                    </span>
                  )}
                  {video.likes > 0 && (
                    <span className="flex items-center gap-1">
                      <Heart className="w-3 h-3" /> {video.likes.toLocaleString()}
                    </span>
                  )}
                </div>
              </div>
            </div>
          ))}
        </div>
      )}

      {/* List View */}
      {viewMode === "list" && (
        <div className="space-y-2">
          {filteredVideos.map((video) => (
            <div
              key={video.id}
              className="glass-card-hover flex items-center gap-4 p-3"
            >
              <div className="relative w-32 aspect-video rounded-lg overflow-hidden flex-shrink-0">
                <img
                  src={video.thumbnail}
                  alt={video.title}
                  className="w-full h-full object-cover"
                />
                <div className="absolute bottom-1 right-1 bg-black/70 text-white text-[10px] px-1.5 py-0.5 rounded">
                  {video.duration}
                </div>
              </div>

              <div className="flex-1 min-w-0">
                <h4 className="text-sm font-semibold text-foreground truncate">
                  {video.title}
                </h4>
                <p className="text-xs text-muted-foreground mt-0.5">
                  {video.category} · {video.style}
                </p>
                <div className="flex items-center gap-3 mt-1.5 text-xs text-muted-foreground">
                  <span>{video.createdAt}</span>
                  {video.views > 0 && (
                    <span>{video.views.toLocaleString()} views</span>
                  )}
                  {video.likes > 0 && (
                    <span>{video.likes.toLocaleString()} likes</span>
                  )}
                </div>
              </div>

              <div className="flex items-center gap-1.5 flex-shrink-0">
                {video.status === "generating" && (
                  <span className="inline-flex items-center gap-1 status-generating text-xs px-2 py-1 rounded-full border">
                    <Loader2 className="w-3 h-3 animate-spin" /> Generating
                  </span>
                )}
                {video.status === "ready" && (
                  <span className="inline-flex items-center gap-1 status-ready text-xs px-2 py-1 rounded-full border">
                    <CheckCircle2 className="w-3 h-3" /> Ready
                  </span>
                )}
                {video.status === "published" && (
                  <span className="inline-flex items-center gap-1 status-published text-xs px-2 py-1 rounded-full border">
                    <Eye className="w-3 h-3" /> Published
                  </span>
                )}

                <button className="p-2 rounded-lg hover:bg-secondary transition-colors">
                  <Copy className="w-3.5 h-3.5 text-muted-foreground" />
                </button>
                <button className="p-2 rounded-lg hover:bg-secondary transition-colors">
                  <Download className="w-3.5 h-3.5 text-muted-foreground" />
                </button>
                <button className="p-2 rounded-lg hover:bg-secondary transition-colors">
                  <Trash2 className="w-3.5 h-3.5 text-muted-foreground hover:text-destructive" />
                </button>
              </div>
            </div>
          ))}
        </div>
      )}

      {filteredVideos.length === 0 && (
        <div className="text-center py-16">
          <div className="w-14 h-14 rounded-2xl bg-secondary mx-auto flex items-center justify-center mb-4">
            <Play className="w-7 h-7 text-muted-foreground" />
          </div>
          <p className="text-foreground font-semibold mb-1">No videos found</p>
          <p className="text-sm text-muted-foreground mb-4">
            Try adjusting your filters or generate a new video.
          </p>
          <Link
            to="/generate"
            className="inline-flex items-center gap-2 gradient-primary text-white rounded-lg px-5 py-2.5 text-sm font-semibold hover:opacity-90 transition-opacity"
          >
            <Sparkles className="w-4 h-4" />
            Generate Video
          </Link>
        </div>
      )}
    </AppLayout>
  );
};

export default ContentLibrary;
