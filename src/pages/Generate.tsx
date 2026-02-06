import { useState } from "react";
import { useSearchParams } from "react-router-dom";
import AppLayout from "@/components/AppLayout";
import {
  Sparkles,
  Video,
  Mic,
  Clock,
  Palette,
  ChevronRight,
  Check,
  Loader2,
  Play,
  Copy,
  Download,
  RefreshCw,
  User,
  Wand2,
} from "lucide-react";
import {
  categories,
  videoStyles,
  toneOptions,
  durationOptions,
  creators,
  topicSuggestions,
} from "@/data/skincare";

const Generate = () => {
  const [searchParams] = useSearchParams();
  const prefilledTopic = searchParams.get("topic") || "";

  const [step, setStep] = useState(1);
  const [isGenerating, setIsGenerating] = useState(false);
  const [isGenerated, setIsGenerated] = useState(false);

  const [topic, setTopic] = useState(prefilledTopic);
  const [category, setCategory] = useState("");
  const [style, setStyle] = useState("");
  const [tone, setTone] = useState("");
  const [duration, setDuration] = useState("60");
  const [creator, setCreator] = useState("");
  const [additionalNotes, setAdditionalNotes] = useState("");

  const [generatedScript, setGeneratedScript] = useState("");

  const handleGenerate = () => {
    setIsGenerating(true);

    // Simulate AI generation
    setTimeout(() => {
      const selectedTone = toneOptions.find((t) => t.value === tone);
      const selectedStyle = videoStyles.find((s) => s.value === style);
      const selectedCreator = creators.find((c) => c.id === creator);

      setGeneratedScript(
        `[HOOK]\n"${
          topic
            ? `You need to hear this about ${topic.toLowerCase()}.`
            : "Stop what you're doing. Your skin needs this."
        }"\n\n[INTRO - ${selectedCreator?.name || "Creator"} on camera]\n"What's up everyone — let me break this down for you real quick."\n\n[BODY]\n"So here's the thing about ${
          topic || "men's skincare"
        }..."\n\n• Point 1: The biggest mistake guys make\n• Point 2: What actually works (backed by dermatologists)\n• Point 3: My personal routine and results\n\n[PRODUCT SHOWCASE]\nClose-up shots of recommended products with text overlays.\n\n[CTA]\n"If this helped, drop a follow. I post skincare content for men every week."\n\n---\nStyle: ${selectedStyle?.label || "Talking Head"}\nTone: ${selectedTone?.label || "Casual"}\nDuration: ~${duration}s\nFormat: Vertical (9:16)\nMusic: Lo-fi background, subtle`
      );

      setIsGenerating(false);
      setIsGenerated(true);
    }, 3000);
  };

  const steps = [
    { num: 1, label: "Topic & Category" },
    { num: 2, label: "Style & Tone" },
    { num: 3, label: "Creator & Duration" },
    { num: 4, label: "Generate" },
  ];

  const canProceed = () => {
    if (step === 1) return topic.trim().length > 0;
    if (step === 2) return style && tone;
    if (step === 3) return duration;
    return true;
  };

  return (
    <AppLayout title="Generate Video" subtitle="Create AI-powered UGC skincare content in seconds.">
      {/* Stepper */}
      <div className="flex items-center gap-2 mb-8">
        {steps.map((s, i) => (
          <div key={s.num} className="flex items-center">
            <button
              onClick={() => s.num < step && setStep(s.num)}
              className={`flex items-center gap-2 px-3 py-1.5 rounded-full text-sm font-medium transition-all ${
                step === s.num
                  ? "gradient-primary text-white"
                  : step > s.num
                  ? "bg-primary/15 text-primary border border-primary/20"
                  : "bg-secondary text-muted-foreground"
              }`}
            >
              {step > s.num ? (
                <Check className="w-3.5 h-3.5" />
              ) : (
                <span className="w-5 h-5 flex items-center justify-center text-xs">
                  {s.num}
                </span>
              )}
              <span className="hidden sm:inline">{s.label}</span>
            </button>
            {i < steps.length - 1 && (
              <ChevronRight className="w-4 h-4 text-muted-foreground mx-1" />
            )}
          </div>
        ))}
      </div>

      <div className="max-w-3xl">
        {/* Step 1: Topic */}
        {step === 1 && (
          <div className="space-y-6">
            <div className="glass-card p-6">
              <div className="flex items-center gap-2 mb-4">
                <Video className="w-5 h-5 text-primary" />
                <h3 className="text-base font-semibold">What's your video about?</h3>
              </div>

              <textarea
                value={topic}
                onChange={(e) => setTopic(e.target.value)}
                placeholder="e.g., Morning skincare routine for oily skin, Why every man needs retinol, Budget products that actually work..."
                className="w-full bg-secondary border border-border rounded-lg px-4 py-3 text-sm text-foreground placeholder:text-muted-foreground focus:outline-none focus:ring-2 focus:ring-primary/50 resize-none h-28"
              />

              {/* Quick suggestions */}
              <div className="mt-4">
                <p className="text-xs text-muted-foreground mb-2">Quick picks:</p>
                <div className="flex flex-wrap gap-2">
                  {topicSuggestions.slice(0, 6).map((suggestion) => (
                    <button
                      key={suggestion}
                      onClick={() => setTopic(suggestion)}
                      className={`text-xs px-3 py-1.5 rounded-full border transition-all ${
                        topic === suggestion
                          ? "border-primary/50 bg-primary/10 text-primary"
                          : "border-border bg-secondary text-muted-foreground hover:text-foreground hover:border-border"
                      }`}
                    >
                      {suggestion}
                    </button>
                  ))}
                </div>
              </div>
            </div>

            {/* Category */}
            <div className="glass-card p-6">
              <div className="flex items-center gap-2 mb-4">
                <Palette className="w-5 h-5 text-primary" />
                <h3 className="text-base font-semibold">Category</h3>
              </div>
              <div className="grid grid-cols-2 sm:grid-cols-3 gap-2">
                {categories.filter((c) => c !== "All").map((cat) => (
                  <button
                    key={cat}
                    onClick={() => setCategory(cat)}
                    className={`px-3 py-2.5 rounded-lg text-sm font-medium border transition-all ${
                      category === cat
                        ? "border-primary/50 bg-primary/10 text-primary"
                        : "border-border bg-secondary/60 text-muted-foreground hover:text-foreground hover:bg-secondary"
                    }`}
                  >
                    {cat}
                  </button>
                ))}
              </div>
            </div>
          </div>
        )}

        {/* Step 2: Style & Tone */}
        {step === 2 && (
          <div className="space-y-6">
            <div className="glass-card p-6">
              <div className="flex items-center gap-2 mb-4">
                <Video className="w-5 h-5 text-primary" />
                <h3 className="text-base font-semibold">Video Style</h3>
              </div>
              <div className="space-y-2">
                {videoStyles.map((s) => (
                  <button
                    key={s.value}
                    onClick={() => setStyle(s.value)}
                    className={`w-full flex items-center justify-between px-4 py-3 rounded-lg border transition-all text-left ${
                      style === s.value
                        ? "border-primary/50 bg-primary/10"
                        : "border-border bg-secondary/60 hover:bg-secondary"
                    }`}
                  >
                    <div>
                      <p
                        className={`text-sm font-medium ${
                          style === s.value ? "text-primary" : "text-foreground"
                        }`}
                      >
                        {s.label}
                      </p>
                      <p className="text-xs text-muted-foreground">{s.description}</p>
                    </div>
                    {style === s.value && (
                      <Check className="w-4 h-4 text-primary flex-shrink-0" />
                    )}
                  </button>
                ))}
              </div>
            </div>

            <div className="glass-card p-6">
              <div className="flex items-center gap-2 mb-4">
                <Mic className="w-5 h-5 text-primary" />
                <h3 className="text-base font-semibold">Tone & Vibe</h3>
              </div>
              <div className="grid grid-cols-2 sm:grid-cols-3 gap-2">
                {toneOptions.map((t) => (
                  <button
                    key={t.value}
                    onClick={() => setTone(t.value)}
                    className={`px-3 py-2.5 rounded-lg text-sm font-medium border transition-all ${
                      tone === t.value
                        ? "border-primary/50 bg-primary/10 text-primary"
                        : "border-border bg-secondary/60 text-muted-foreground hover:text-foreground hover:bg-secondary"
                    }`}
                  >
                    {t.label}
                  </button>
                ))}
              </div>
            </div>
          </div>
        )}

        {/* Step 3: Creator & Duration */}
        {step === 3 && (
          <div className="space-y-6">
            <div className="glass-card p-6">
              <div className="flex items-center gap-2 mb-4">
                <User className="w-5 h-5 text-primary" />
                <h3 className="text-base font-semibold">AI Creator Persona</h3>
                <span className="text-xs text-muted-foreground">(optional)</span>
              </div>
              <div className="grid grid-cols-1 sm:grid-cols-2 gap-3">
                {creators.map((c) => (
                  <button
                    key={c.id}
                    onClick={() => setCreator(c.id)}
                    className={`flex items-center gap-3 px-4 py-3 rounded-lg border transition-all text-left ${
                      creator === c.id
                        ? "border-primary/50 bg-primary/10"
                        : "border-border bg-secondary/60 hover:bg-secondary"
                    }`}
                  >
                    <img
                      src={c.avatar}
                      alt={c.name}
                      className="w-10 h-10 rounded-full object-cover"
                    />
                    <div>
                      <p
                        className={`text-sm font-medium ${
                          creator === c.id ? "text-primary" : "text-foreground"
                        }`}
                      >
                        {c.name}
                      </p>
                      <p className="text-xs text-muted-foreground">{c.style}</p>
                    </div>
                    {creator === c.id && (
                      <Check className="w-4 h-4 text-primary ml-auto flex-shrink-0" />
                    )}
                  </button>
                ))}
              </div>
            </div>

            <div className="glass-card p-6">
              <div className="flex items-center gap-2 mb-4">
                <Clock className="w-5 h-5 text-primary" />
                <h3 className="text-base font-semibold">Video Duration</h3>
              </div>
              <div className="grid grid-cols-3 sm:grid-cols-5 gap-2">
                {durationOptions.map((d) => (
                  <button
                    key={d.value}
                    onClick={() => setDuration(d.value)}
                    className={`px-3 py-3 rounded-lg border text-center transition-all ${
                      duration === d.value
                        ? "border-primary/50 bg-primary/10"
                        : "border-border bg-secondary/60 hover:bg-secondary"
                    }`}
                  >
                    <p
                      className={`text-sm font-semibold ${
                        duration === d.value ? "text-primary" : "text-foreground"
                      }`}
                    >
                      {d.label}
                    </p>
                    <p className="text-xs text-muted-foreground">{d.description}</p>
                  </button>
                ))}
              </div>
            </div>

            {/* Additional notes */}
            <div className="glass-card p-6">
              <div className="flex items-center gap-2 mb-4">
                <Wand2 className="w-5 h-5 text-primary" />
                <h3 className="text-base font-semibold">Additional Notes</h3>
                <span className="text-xs text-muted-foreground">(optional)</span>
              </div>
              <textarea
                value={additionalNotes}
                onChange={(e) => setAdditionalNotes(e.target.value)}
                placeholder="Any specific products to mention, target audience details, or special instructions..."
                className="w-full bg-secondary border border-border rounded-lg px-4 py-3 text-sm text-foreground placeholder:text-muted-foreground focus:outline-none focus:ring-2 focus:ring-primary/50 resize-none h-24"
              />
            </div>
          </div>
        )}

        {/* Step 4: Generate / Result */}
        {step === 4 && (
          <div className="space-y-6">
            {!isGenerated && !isGenerating && (
              <div className="glass-card p-8 text-center">
                <div className="w-16 h-16 rounded-2xl gradient-primary mx-auto flex items-center justify-center mb-4 glow-primary">
                  <Sparkles className="w-8 h-8 text-white" />
                </div>
                <h3 className="text-lg font-bold mb-2">Ready to Generate</h3>
                <p className="text-sm text-muted-foreground mb-6 max-w-md mx-auto">
                  Your AI video will include a hook, script, visual directions, and
                  recommended format — all tailored for men's skincare content.
                </p>

                {/* Summary */}
                <div className="glass-card p-4 text-left mb-6 max-w-md mx-auto">
                  <h4 className="text-xs uppercase tracking-wider text-muted-foreground mb-3">
                    Summary
                  </h4>
                  <div className="space-y-2 text-sm">
                    <div className="flex justify-between">
                      <span className="text-muted-foreground">Topic</span>
                      <span className="text-foreground font-medium truncate ml-4 max-w-[200px]">
                        {topic || "—"}
                      </span>
                    </div>
                    <div className="flex justify-between">
                      <span className="text-muted-foreground">Category</span>
                      <span className="text-foreground font-medium">
                        {category || "Auto-detect"}
                      </span>
                    </div>
                    <div className="flex justify-between">
                      <span className="text-muted-foreground">Style</span>
                      <span className="text-foreground font-medium">
                        {videoStyles.find((s) => s.value === style)?.label || "—"}
                      </span>
                    </div>
                    <div className="flex justify-between">
                      <span className="text-muted-foreground">Tone</span>
                      <span className="text-foreground font-medium">
                        {toneOptions.find((t) => t.value === tone)?.label || "—"}
                      </span>
                    </div>
                    <div className="flex justify-between">
                      <span className="text-muted-foreground">Duration</span>
                      <span className="text-foreground font-medium">
                        {durationOptions.find((d) => d.value === duration)?.label || "—"}
                      </span>
                    </div>
                    <div className="flex justify-between">
                      <span className="text-muted-foreground">Creator</span>
                      <span className="text-foreground font-medium">
                        {creators.find((c) => c.id === creator)?.name || "Default"}
                      </span>
                    </div>
                  </div>
                </div>

                <button
                  onClick={handleGenerate}
                  className="gradient-primary text-white rounded-lg px-8 py-3 text-sm font-semibold hover:opacity-90 transition-opacity inline-flex items-center gap-2 glow-primary"
                >
                  <Sparkles className="w-4 h-4" />
                  Generate Video Content
                </button>
              </div>
            )}

            {isGenerating && (
              <div className="glass-card p-12 text-center">
                <div className="w-16 h-16 rounded-2xl gradient-primary mx-auto flex items-center justify-center mb-4 animate-pulse glow-primary">
                  <Loader2 className="w-8 h-8 text-white animate-spin" />
                </div>
                <h3 className="text-lg font-bold mb-2">Generating Your Video</h3>
                <p className="text-sm text-muted-foreground">
                  AI is crafting your script, visuals, and format...
                </p>
                <div className="mt-6 w-64 mx-auto">
                  <div className="w-full bg-muted rounded-full h-1.5 overflow-hidden">
                    <div className="gradient-primary h-1.5 rounded-full animate-pulse" style={{ width: "60%" }} />
                  </div>
                </div>
              </div>
            )}

            {isGenerated && (
              <div className="space-y-4">
                {/* Generated Script */}
                <div className="glass-card p-6">
                  <div className="flex items-center justify-between mb-4">
                    <div className="flex items-center gap-2">
                      <Sparkles className="w-5 h-5 text-primary" />
                      <h3 className="text-base font-semibold">Generated Script</h3>
                    </div>
                    <div className="flex items-center gap-2">
                      <button
                        onClick={() => navigator.clipboard.writeText(generatedScript)}
                        className="p-2 rounded-lg hover:bg-secondary transition-colors text-muted-foreground hover:text-foreground"
                        title="Copy script"
                      >
                        <Copy className="w-4 h-4" />
                      </button>
                      <button
                        onClick={() => {
                          setIsGenerated(false);
                          setIsGenerating(false);
                        }}
                        className="p-2 rounded-lg hover:bg-secondary transition-colors text-muted-foreground hover:text-foreground"
                        title="Regenerate"
                      >
                        <RefreshCw className="w-4 h-4" />
                      </button>
                    </div>
                  </div>
                  <pre className="whitespace-pre-wrap text-sm text-foreground/90 bg-secondary/60 rounded-lg p-4 border border-border font-mono leading-relaxed">
                    {generatedScript}
                  </pre>
                </div>

                {/* Preview placeholder */}
                <div className="glass-card p-6">
                  <div className="flex items-center gap-2 mb-4">
                    <Play className="w-5 h-5 text-primary" />
                    <h3 className="text-base font-semibold">Video Preview</h3>
                  </div>
                  <div className="aspect-[9/16] max-w-[280px] mx-auto bg-secondary rounded-2xl border border-border flex flex-col items-center justify-center">
                    <div className="w-12 h-12 rounded-full gradient-primary flex items-center justify-center mb-3 glow-primary">
                      <Play className="w-6 h-6 text-white ml-0.5" />
                    </div>
                    <p className="text-sm font-medium text-foreground">Preview Ready</p>
                    <p className="text-xs text-muted-foreground mt-1">Tap to play</p>
                  </div>
                </div>

                {/* Actions */}
                <div className="flex items-center gap-3">
                  <button className="flex-1 gradient-primary text-white rounded-lg px-4 py-3 text-sm font-semibold hover:opacity-90 transition-opacity inline-flex items-center justify-center gap-2">
                    <Download className="w-4 h-4" />
                    Export Video
                  </button>
                  <button
                    onClick={() => {
                      setIsGenerated(false);
                      setIsGenerating(false);
                      setStep(1);
                      setTopic("");
                      setCategory("");
                      setStyle("");
                      setTone("");
                      setDuration("60");
                      setCreator("");
                    }}
                    className="flex-1 bg-secondary border border-border text-foreground rounded-lg px-4 py-3 text-sm font-semibold hover:bg-secondary/80 transition-colors inline-flex items-center justify-center gap-2"
                  >
                    <RefreshCw className="w-4 h-4" />
                    Create Another
                  </button>
                </div>
              </div>
            )}
          </div>
        )}

        {/* Navigation buttons */}
        {step < 4 && (
          <div className="flex items-center justify-between mt-6">
            <button
              onClick={() => setStep((s) => Math.max(1, s - 1))}
              className={`px-4 py-2.5 rounded-lg text-sm font-medium transition-all ${
                step === 1
                  ? "invisible"
                  : "bg-secondary border border-border text-foreground hover:bg-secondary/80"
              }`}
            >
              Back
            </button>
            <button
              onClick={() => setStep((s) => Math.min(4, s + 1))}
              disabled={!canProceed()}
              className="gradient-primary text-white rounded-lg px-6 py-2.5 text-sm font-semibold hover:opacity-90 transition-opacity inline-flex items-center gap-2 disabled:opacity-40 disabled:cursor-not-allowed"
            >
              {step === 3 ? "Review & Generate" : "Continue"}
              <ChevronRight className="w-4 h-4" />
            </button>
          </div>
        )}
      </div>
    </AppLayout>
  );
};

export default Generate;
