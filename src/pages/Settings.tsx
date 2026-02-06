import { useState } from "react";
import AppLayout from "@/components/AppLayout";
import {
  User,
  Bell,
  Palette,
  Globe,
  Shield,
  Save,
  Camera,
} from "lucide-react";

const Settings = () => {
  const [brandName, setBrandName] = useState("GlowUp Studio");
  const [niche, setNiche] = useState("Men's Skincare");
  const [defaultTone, setDefaultTone] = useState("casual");
  const [defaultDuration, setDefaultDuration] = useState("60");
  const [autoPublish, setAutoPublish] = useState(false);
  const [emailNotifications, setEmailNotifications] = useState(true);
  const [watermark, setWatermark] = useState(true);

  return (
    <AppLayout title="Settings" subtitle="Manage your account and preferences.">
      <div className="max-w-2xl space-y-6">
        {/* Profile */}
        <div className="glass-card p-6">
          <div className="flex items-center gap-2 mb-5">
            <User className="w-5 h-5 text-primary" />
            <h3 className="text-base font-semibold">Profile</h3>
          </div>

          <div className="flex items-center gap-4 mb-6">
            <div className="relative">
              <div className="w-16 h-16 rounded-full gradient-primary flex items-center justify-center text-white text-xl font-bold">
                U
              </div>
              <button className="absolute -bottom-1 -right-1 w-6 h-6 rounded-full bg-secondary border border-border flex items-center justify-center hover:bg-muted transition-colors">
                <Camera className="w-3 h-3 text-muted-foreground" />
              </button>
            </div>
            <div>
              <p className="text-sm font-semibold text-foreground">User</p>
              <p className="text-xs text-muted-foreground">Free Plan · 14/50 videos used</p>
            </div>
          </div>

          <div className="space-y-4">
            <div>
              <label className="text-xs font-medium text-muted-foreground mb-1.5 block">
                Brand Name
              </label>
              <input
                type="text"
                value={brandName}
                onChange={(e) => setBrandName(e.target.value)}
                className="w-full bg-secondary border border-border rounded-lg px-3 py-2.5 text-sm text-foreground focus:outline-none focus:ring-2 focus:ring-primary/50"
              />
            </div>
            <div>
              <label className="text-xs font-medium text-muted-foreground mb-1.5 block">
                Content Niche
              </label>
              <input
                type="text"
                value={niche}
                onChange={(e) => setNiche(e.target.value)}
                className="w-full bg-secondary border border-border rounded-lg px-3 py-2.5 text-sm text-foreground focus:outline-none focus:ring-2 focus:ring-primary/50"
              />
            </div>
          </div>
        </div>

        {/* Content Defaults */}
        <div className="glass-card p-6">
          <div className="flex items-center gap-2 mb-5">
            <Palette className="w-5 h-5 text-primary" />
            <h3 className="text-base font-semibold">Content Defaults</h3>
          </div>

          <div className="space-y-4">
            <div>
              <label className="text-xs font-medium text-muted-foreground mb-1.5 block">
                Default Tone
              </label>
              <select
                value={defaultTone}
                onChange={(e) => setDefaultTone(e.target.value)}
                className="w-full bg-secondary border border-border rounded-lg px-3 py-2.5 text-sm text-foreground focus:outline-none focus:ring-2 focus:ring-primary/50"
              >
                <option value="casual">Casual & Relatable</option>
                <option value="expert">Expert & Authoritative</option>
                <option value="funny">Funny & Entertaining</option>
                <option value="motivational">Motivational & Inspiring</option>
                <option value="minimal">Clean & Minimal</option>
              </select>
            </div>
            <div>
              <label className="text-xs font-medium text-muted-foreground mb-1.5 block">
                Default Duration
              </label>
              <select
                value={defaultDuration}
                onChange={(e) => setDefaultDuration(e.target.value)}
                className="w-full bg-secondary border border-border rounded-lg px-3 py-2.5 text-sm text-foreground focus:outline-none focus:ring-2 focus:ring-primary/50"
              >
                <option value="15">15 seconds</option>
                <option value="30">30 seconds</option>
                <option value="60">60 seconds</option>
                <option value="90">90 seconds</option>
                <option value="180">3 minutes</option>
              </select>
            </div>

            <div className="flex items-center justify-between py-2">
              <div>
                <p className="text-sm font-medium text-foreground">Add Watermark</p>
                <p className="text-xs text-muted-foreground">Show brand watermark on generated videos</p>
              </div>
              <button
                onClick={() => setWatermark(!watermark)}
                className={`w-10 h-6 rounded-full transition-colors flex items-center ${
                  watermark ? "bg-primary justify-end" : "bg-muted justify-start"
                }`}
              >
                <div className="w-4 h-4 rounded-full bg-white mx-1 transition-all" />
              </button>
            </div>
          </div>
        </div>

        {/* Publishing */}
        <div className="glass-card p-6">
          <div className="flex items-center gap-2 mb-5">
            <Globe className="w-5 h-5 text-primary" />
            <h3 className="text-base font-semibold">Publishing</h3>
          </div>

          <div className="space-y-3">
            <div className="flex items-center justify-between py-2">
              <div>
                <p className="text-sm font-medium text-foreground">Auto-Publish</p>
                <p className="text-xs text-muted-foreground">
                  Automatically publish videos when generation completes
                </p>
              </div>
              <button
                onClick={() => setAutoPublish(!autoPublish)}
                className={`w-10 h-6 rounded-full transition-colors flex items-center ${
                  autoPublish ? "bg-primary justify-end" : "bg-muted justify-start"
                }`}
              >
                <div className="w-4 h-4 rounded-full bg-white mx-1 transition-all" />
              </button>
            </div>
          </div>
        </div>

        {/* Notifications */}
        <div className="glass-card p-6">
          <div className="flex items-center gap-2 mb-5">
            <Bell className="w-5 h-5 text-primary" />
            <h3 className="text-base font-semibold">Notifications</h3>
          </div>

          <div className="flex items-center justify-between py-2">
            <div>
              <p className="text-sm font-medium text-foreground">Email Notifications</p>
              <p className="text-xs text-muted-foreground">
                Get notified when videos finish generating
              </p>
            </div>
            <button
              onClick={() => setEmailNotifications(!emailNotifications)}
              className={`w-10 h-6 rounded-full transition-colors flex items-center ${
                emailNotifications ? "bg-primary justify-end" : "bg-muted justify-start"
              }`}
            >
              <div className="w-4 h-4 rounded-full bg-white mx-1 transition-all" />
            </button>
          </div>
        </div>

        {/* Save */}
        <button className="gradient-primary text-white rounded-lg px-6 py-3 text-sm font-semibold hover:opacity-90 transition-opacity inline-flex items-center gap-2">
          <Save className="w-4 h-4" />
          Save Changes
        </button>
      </div>
    </AppLayout>
  );
};

export default Settings;
