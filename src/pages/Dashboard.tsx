import { Link } from "react-router-dom";
import AppLayout from "@/components/AppLayout";
import {
  Sparkles,
  Video,
  Eye,
  Heart,
  TrendingUp,
  ArrowRight,
  Play,
  Clock,
  Loader2,
  CheckCircle2,
  FileText,
} from "lucide-react";
import { generatedVideos, topicSuggestions } from "@/data/skincare";

const stats = [
  {
    label: "Total Videos",
    value: "14",
    change: "+3 this week",
    icon: Video,
    color: "text-primary",
    bgColor: "bg-primary/10",
  },
  {
    label: "Total Views",
    value: "45.9K",
    change: "+12% vs last week",
    icon: Eye,
    color: "text-emerald-400",
    bgColor: "bg-emerald-400/10",
  },
  {
    label: "Total Likes",
    value: "3,644",
    change: "+8% vs last week",
    icon: Heart,
    color: "text-rose-400",
    bgColor: "bg-rose-400/10",
  },
  {
    label: "Engagement Rate",
    value: "7.9%",
    change: "+0.4% vs last week",
    icon: TrendingUp,
    color: "text-amber-400",
    bgColor: "bg-amber-400/10",
  },
];

const Dashboard = () => {
  const recentVideos = generatedVideos.slice(0, 4);
  const randomTopics = topicSuggestions.slice(0, 4);

  return (
    <AppLayout title="Dashboard" subtitle="Welcome back. Here's your content overview.">
      {/* Stats Grid */}
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-4 mb-8">
        {stats.map((stat) => {
          const Icon = stat.icon;
          return (
            <div key={stat.label} className="glass-card p-5">
              <div className="flex items-center justify-between mb-3">
                <div className={`p-2 rounded-lg ${stat.bgColor}`}>
                  <Icon className={`w-4 h-4 ${stat.color}`} />
                </div>
              </div>
              <p className="text-2xl font-bold text-foreground">{stat.value}</p>
              <p className="text-xs text-muted-foreground mt-1">{stat.label}</p>
              <p className={`text-xs mt-2 ${stat.color}`}>{stat.change}</p>
            </div>
          );
        })}
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
        {/* Quick Generate */}
        <div className="lg:col-span-1">
          <div className="glass-card p-6 h-full">
            <div className="flex items-center gap-2 mb-4">
              <Sparkles className="w-5 h-5 text-primary" />
              <h3 className="text-base font-semibold text-foreground">Quick Generate</h3>
            </div>
            <p className="text-sm text-muted-foreground mb-4">
              Pick a topic or type your own to generate a video instantly.
            </p>
            <div className="space-y-2 mb-5">
              {randomTopics.map((topic) => (
                <Link
                  key={topic}
                  to={`/generate?topic=${encodeURIComponent(topic)}`}
                  className="block w-full text-left px-3 py-2.5 rounded-lg bg-secondary/60 hover:bg-secondary text-sm text-foreground/80 hover:text-foreground transition-colors border border-transparent hover:border-border"
                >
                  {topic}
                </Link>
              ))}
            </div>
            <Link
              to="/generate"
              className="flex items-center justify-center gap-2 w-full gradient-primary text-white rounded-lg px-4 py-3 text-sm font-semibold hover:opacity-90 transition-opacity"
            >
              <Sparkles className="w-4 h-4" />
              Generate Custom Video
            </Link>
          </div>
        </div>

        {/* Recent Videos */}
        <div className="lg:col-span-2">
          <div className="flex items-center justify-between mb-4">
            <h3 className="text-base font-semibold text-foreground">Recent Videos</h3>
            <Link
              to="/library"
              className="text-sm text-primary hover:text-primary/80 flex items-center gap-1 transition-colors"
            >
              View all <ArrowRight className="w-3.5 h-3.5" />
            </Link>
          </div>

          <div className="grid grid-cols-1 sm:grid-cols-2 gap-4">
            {recentVideos.map((video) => (
              <div key={video.id} className="glass-card-hover group overflow-hidden">
                {/* Thumbnail */}
                <div className="relative aspect-video overflow-hidden">
                  <img
                    src={video.thumbnail}
                    alt={video.title}
                    className="w-full h-full object-cover transition-transform duration-500 group-hover:scale-105"
                  />
                  <div className="absolute inset-0 bg-black/40 opacity-0 group-hover:opacity-100 transition-opacity flex items-center justify-center">
                    <div className="w-10 h-10 rounded-full bg-white/20 backdrop-blur-sm flex items-center justify-center">
                      <Play className="w-5 h-5 text-white ml-0.5" />
                    </div>
                  </div>
                  {/* Duration badge */}
                  <div className="absolute bottom-2 right-2 bg-black/70 text-white text-xs px-2 py-0.5 rounded">
                    {video.duration}
                  </div>
                  {/* Status badge */}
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

                {/* Info */}
                <div className="p-4">
                  <h4 className="text-sm font-semibold text-foreground truncate">
                    {video.title}
                  </h4>
                  <div className="flex items-center gap-3 mt-2 text-xs text-muted-foreground">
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
        </div>
      </div>

      {/* Trending Topics */}
      <div className="mt-8">
        <div className="flex items-center justify-between mb-4">
          <h3 className="text-base font-semibold text-foreground">Trending Topics</h3>
          <Link
            to="/scripts"
            className="text-sm text-primary hover:text-primary/80 flex items-center gap-1 transition-colors"
          >
            Browse scripts <ArrowRight className="w-3.5 h-3.5" />
          </Link>
        </div>
        <div className="flex flex-wrap gap-2">
          {topicSuggestions.map((topic) => (
            <Link
              key={topic}
              to={`/generate?topic=${encodeURIComponent(topic)}`}
              className="inline-flex items-center gap-1.5 px-3 py-1.5 rounded-full bg-secondary border border-border text-sm text-muted-foreground hover:text-foreground hover:border-primary/30 transition-all"
            >
              <FileText className="w-3 h-3" />
              {topic}
            </Link>
          ))}
        </div>
      </div>
    </AppLayout>
  );
};

export default Dashboard;
