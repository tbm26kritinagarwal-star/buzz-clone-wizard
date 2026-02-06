export interface VideoTemplate {
  id: string;
  title: string;
  description: string;
  category: string;
  duration: string;
  thumbnail: string;
  style: "talking-head" | "product-demo" | "tutorial" | "before-after" | "lifestyle";
  hooks: string[];
  scriptOutline: string[];
}

export interface GeneratedVideo {
  id: string;
  title: string;
  script: string;
  status: "generating" | "ready" | "published";
  createdAt: string;
  duration: string;
  thumbnail: string;
  views: number;
  likes: number;
  category: string;
  style: string;
}

export interface ScriptTemplate {
  id: string;
  title: string;
  category: string;
  hook: string;
  body: string;
  cta: string;
  estimatedDuration: string;
  tone: string;
}

export interface Creator {
  id: string;
  name: string;
  avatar: string;
  style: string;
  voiceTone: string;
}

export const categories = [
  "All",
  "Morning Routine",
  "Night Routine",
  "Product Review",
  "Skincare Tips",
  "Anti-Aging",
  "Acne Care",
  "Beard & Skin",
  "Sun Protection",
] as const;

export const videoStyles = [
  { value: "talking-head", label: "Talking Head", description: "Direct-to-camera style" },
  { value: "product-demo", label: "Product Demo", description: "Close-up product showcase" },
  { value: "tutorial", label: "Step-by-Step Tutorial", description: "Guided walkthrough" },
  { value: "before-after", label: "Before & After", description: "Transformation reveal" },
  { value: "lifestyle", label: "Lifestyle", description: "Day-in-the-life format" },
] as const;

export const toneOptions = [
  { value: "casual", label: "Casual & Relatable" },
  { value: "expert", label: "Expert & Authoritative" },
  { value: "funny", label: "Funny & Entertaining" },
  { value: "motivational", label: "Motivational & Inspiring" },
  { value: "minimal", label: "Clean & Minimal" },
] as const;

export const durationOptions = [
  { value: "15", label: "15 seconds", description: "Quick hook" },
  { value: "30", label: "30 seconds", description: "Short-form" },
  { value: "60", label: "60 seconds", description: "Standard UGC" },
  { value: "90", label: "90 seconds", description: "Extended" },
  { value: "180", label: "3 minutes", description: "Deep dive" },
] as const;

export const creators: Creator[] = [
  { id: "c1", name: "Alex", avatar: "https://images.unsplash.com/photo-1507003211169-0a1dd7228f2d?w=100&h=100&fit=crop&crop=face", style: "Casual & Direct", voiceTone: "Deep, confident" },
  { id: "c2", name: "Marcus", avatar: "https://images.unsplash.com/photo-1500648767791-00dcc994a43e?w=100&h=100&fit=crop&crop=face", style: "Expert & Educational", voiceTone: "Calm, measured" },
  { id: "c3", name: "Jay", avatar: "https://images.unsplash.com/photo-1506794778202-cad84cf45f1d?w=100&h=100&fit=crop&crop=face", style: "Funny & Relatable", voiceTone: "Energetic, humorous" },
  { id: "c4", name: "Raj", avatar: "https://images.unsplash.com/photo-1472099645785-5658abf4ff4e?w=100&h=100&fit=crop&crop=face", style: "Minimal & Clean", voiceTone: "Smooth, chill" },
  { id: "c5", name: "Devon", avatar: "https://images.unsplash.com/photo-1519085360753-af0119f7cbe7?w=100&h=100&fit=crop&crop=face", style: "Motivational", voiceTone: "Powerful, inspiring" },
];

export const scriptTemplates: ScriptTemplate[] = [
  {
    id: "s1",
    title: "Morning Skincare Routine (Quick)",
    category: "Morning Routine",
    hook: "Bro, your morning routine is probably why your skin looks tired. Here's what I do instead.",
    body: "Step 1: Gentle cleanser — not that harsh bar soap. Step 2: Vitamin C serum — this is the game changer. Step 3: Lightweight moisturizer. Step 4: SPF 50. Yes, every single day.",
    cta: "Save this and try it for 2 weeks. Your skin will thank you.",
    estimatedDuration: "30s",
    tone: "casual",
  },
  {
    id: "s2",
    title: "Why Men Need Sunscreen Daily",
    category: "Sun Protection",
    hook: "You're aging 10x faster than you need to. And the fix costs $15.",
    body: "UV damage is the #1 cause of premature aging in men. We skip sunscreen because no one told us. Here's the truth: even on cloudy days, UVA rays penetrate through. A good SPF 50 takes 10 seconds to apply and protects you from wrinkles, dark spots, and skin cancer.",
    cta: "Drop a comment if you want my top 3 sunscreen picks for men.",
    estimatedDuration: "60s",
    tone: "expert",
  },
  {
    id: "s3",
    title: "Night Routine for Clear Skin",
    category: "Night Routine",
    hook: "Your pillow is ruining your skin. Here's the fix.",
    body: "Night time is when your skin repairs itself. Step 1: Double cleanse — oil cleanser first, then water-based. Step 2: Retinol serum — start with 0.3% if you're new. Step 3: Night cream — something thick and hydrating. Step 4: Change your pillowcase twice a week.",
    cta: "Follow for more skincare tips that actually work.",
    estimatedDuration: "60s",
    tone: "casual",
  },
  {
    id: "s4",
    title: "Retinol Beginner Guide for Men",
    category: "Anti-Aging",
    hook: "Started retinol 3 months ago. Here's what happened to my face.",
    body: "Week 1-2: Slight dryness and peeling. Normal. Week 3-4: Skin started looking smoother. Week 5-8: Fine lines around my eyes started fading. Month 3: People started asking what I'm doing differently. The key? Start slow — 2-3 times a week. Always use it at night. Always follow with moisturizer.",
    cta: "Want my exact retinol routine? Comment 'RETINOL' below.",
    estimatedDuration: "60s",
    tone: "motivational",
  },
  {
    id: "s5",
    title: "3 Products Every Guy Needs",
    category: "Product Review",
    hook: "You don't need 10 products. You need these 3.",
    body: "Product 1: A solid face wash — CeraVe or La Roche-Posay. Product 2: A moisturizer with hyaluronic acid. Product 3: SPF 50 that doesn't leave a white cast. That's it. That's the whole routine. Stop overcomplicating it.",
    cta: "Save this. Share it with your boys. Thank me later.",
    estimatedDuration: "30s",
    tone: "casual",
  },
  {
    id: "s6",
    title: "Beard + Skincare Combo",
    category: "Beard & Skin",
    hook: "Having a beard doesn't mean you can skip skincare. It means you need MORE.",
    body: "The skin under your beard gets dry, itchy, and breaks out if you ignore it. Here's the move: Use a beard wash that's also gentle on skin. Apply beard oil — it moisturizes the skin underneath. Exfoliate 2x a week around the beard line. Don't forget SPF on exposed areas.",
    cta: "Beard gang, what's your go-to beard oil? Drop it below.",
    estimatedDuration: "45s",
    tone: "casual",
  },
  {
    id: "s7",
    title: "Acne Scars Recovery",
    category: "Acne Care",
    hook: "I cleared my acne. But the scars stayed. Here's how I'm fading them.",
    body: "First — stop picking. I know, but stop. For dark marks: Vitamin C serum in the morning, niacinamide at night. For texture: Retinol 2-3x per week. For stubborn scars: Consider micro-needling or chemical peels with a dermatologist. It takes time — we're talking 3-6 months. But it works.",
    cta: "Dealing with acne scars? You're not alone. Follow for the journey.",
    estimatedDuration: "60s",
    tone: "motivational",
  },
  {
    id: "s8",
    title: "Skincare on a Budget",
    category: "Skincare Tips",
    hook: "Good skincare doesn't have to cost $200. Here's a routine under $30.",
    body: "CeraVe Foaming Cleanser — $10. The Ordinary Niacinamide — $6. CeraVe Moisturizing Cream — $8. Any drugstore SPF 50 — $8. Total: $32. That's less than one night out. And this routine covers cleansing, treatment, moisture, and protection.",
    cta: "Budget skincare can work. Don't let anyone tell you different.",
    estimatedDuration: "45s",
    tone: "casual",
  },
];

export const videoTemplates: VideoTemplate[] = [
  {
    id: "t1",
    title: "Quick Morning Routine",
    description: "Fast-paced morning skincare walkthrough with product close-ups",
    category: "Morning Routine",
    duration: "30s",
    thumbnail: "https://images.unsplash.com/photo-1556228578-0d85b1a4d571?w=400&h=300&fit=crop",
    style: "tutorial",
    hooks: [
      "My 60-second morning routine that changed everything",
      "3 steps to wake up with better skin",
      "The morning routine dermatologists actually recommend",
    ],
    scriptOutline: ["Hook & intro", "Step 1: Cleanser demo", "Step 2: Serum application", "Step 3: Moisturizer + SPF", "Results & CTA"],
  },
  {
    id: "t2",
    title: "Product Review (Single)",
    description: "In-depth review of one skincare product with honest opinion",
    category: "Product Review",
    duration: "60s",
    thumbnail: "https://images.unsplash.com/photo-1570194065650-d99fb4ee4037?w=400&h=300&fit=crop",
    style: "talking-head",
    hooks: [
      "Is this $15 product worth the hype? Honest review.",
      "I tried this for 30 days. Here's the truth.",
      "The product every dermatologist recommends — does it work?",
    ],
    scriptOutline: ["Hook", "Product intro & claims", "My experience", "Before/after", "Final verdict & rating"],
  },
  {
    id: "t3",
    title: "Transformation Reveal",
    description: "Before and after skincare transformation with emotional storytelling",
    category: "Anti-Aging",
    duration: "60s",
    thumbnail: "https://images.unsplash.com/photo-1621607512214-68297480165e?w=400&h=300&fit=crop",
    style: "before-after",
    hooks: [
      "6 months of consistency. Same mirror. Different face.",
      "They said men don't need skincare. Look at the difference.",
      "Started at rock bottom. Here's my skin now.",
    ],
    scriptOutline: ["Emotional hook", "Before state", "What I changed", "The journey", "After reveal & tips"],
  },
  {
    id: "t4",
    title: "Myth Buster",
    description: "Debunk common men's skincare myths with facts",
    category: "Skincare Tips",
    duration: "45s",
    thumbnail: "https://images.unsplash.com/photo-1612817288484-6f916006741a?w=400&h=300&fit=crop",
    style: "talking-head",
    hooks: [
      "5 skincare myths men still believe in 2026",
      "Your barber lied to you about skincare",
      "Stop doing this to your face. Seriously.",
    ],
    scriptOutline: ["Provocative hook", "Myth #1 + truth", "Myth #2 + truth", "Myth #3 + truth", "What to do instead"],
  },
  {
    id: "t5",
    title: "Night Routine Deep Dive",
    description: "Detailed nighttime skincare routine with layering tips",
    category: "Night Routine",
    duration: "90s",
    thumbnail: "https://images.unsplash.com/photo-1596755389378-c31d21fd1273?w=400&h=300&fit=crop",
    style: "tutorial",
    hooks: [
      "Your skin heals while you sleep — if you let it",
      "The night routine that fixed my dull skin",
      "Do this before bed. Wake up looking 5 years younger.",
    ],
    scriptOutline: ["Hook about sleep & skin", "Remove the day (double cleanse)", "Treatment step (retinol/acids)", "Hydration layer", "Occlusive seal", "Pillow tip & CTA"],
  },
  {
    id: "t6",
    title: "Ingredient Spotlight",
    description: "Deep dive into one key skincare ingredient",
    category: "Skincare Tips",
    duration: "60s",
    thumbnail: "https://images.unsplash.com/photo-1608248543803-ba4f8c70ae0b?w=400&h=300&fit=crop",
    style: "talking-head",
    hooks: [
      "This one ingredient does what 5 products can't",
      "The ingredient your dermatologist wishes you'd use",
      "Stop scrolling. You need to know about this.",
    ],
    scriptOutline: ["Attention-grabbing hook", "Ingredient name & what it does", "How it works on skin", "How to use it", "Product recommendations"],
  },
];

export const generatedVideos: GeneratedVideo[] = [
  {
    id: "v1",
    title: "Morning Skincare in 60 Seconds",
    script: "Your morning routine is probably why your skin looks tired...",
    status: "published",
    createdAt: "2026-02-05",
    duration: "0:58",
    thumbnail: "https://images.unsplash.com/photo-1556228578-0d85b1a4d571?w=400&h=300&fit=crop",
    views: 12400,
    likes: 890,
    category: "Morning Routine",
    style: "tutorial",
  },
  {
    id: "v2",
    title: "Why SPF is Non-Negotiable",
    script: "You're aging 10x faster than you need to...",
    status: "published",
    createdAt: "2026-02-04",
    duration: "1:02",
    thumbnail: "https://images.unsplash.com/photo-1570194065650-d99fb4ee4037?w=400&h=300&fit=crop",
    views: 8900,
    likes: 654,
    category: "Sun Protection",
    style: "talking-head",
  },
  {
    id: "v3",
    title: "3 Month Retinol Transformation",
    script: "Started retinol 3 months ago...",
    status: "published",
    createdAt: "2026-02-03",
    duration: "1:15",
    thumbnail: "https://images.unsplash.com/photo-1621607512214-68297480165e?w=400&h=300&fit=crop",
    views: 24600,
    likes: 2100,
    category: "Anti-Aging",
    style: "before-after",
  },
  {
    id: "v4",
    title: "Budget Skincare That Works",
    script: "Good skincare doesn't have to cost $200...",
    status: "ready",
    createdAt: "2026-02-06",
    duration: "0:45",
    thumbnail: "https://images.unsplash.com/photo-1612817288484-6f916006741a?w=400&h=300&fit=crop",
    views: 0,
    likes: 0,
    category: "Skincare Tips",
    style: "talking-head",
  },
  {
    id: "v5",
    title: "Night Routine for Clear Skin",
    script: "Your pillow is ruining your skin...",
    status: "ready",
    createdAt: "2026-02-06",
    duration: "1:30",
    thumbnail: "https://images.unsplash.com/photo-1596755389378-c31d21fd1273?w=400&h=300&fit=crop",
    views: 0,
    likes: 0,
    category: "Night Routine",
    style: "tutorial",
  },
  {
    id: "v6",
    title: "Acne Scars — My Honest Journey",
    script: "I cleared my acne. But the scars stayed...",
    status: "generating",
    createdAt: "2026-02-06",
    duration: "1:05",
    thumbnail: "https://images.unsplash.com/photo-1608248543803-ba4f8c70ae0b?w=400&h=300&fit=crop",
    views: 0,
    likes: 0,
    category: "Acne Care",
    style: "before-after",
  },
];

export const topicSuggestions = [
  "How to layer skincare products correctly",
  "The truth about expensive vs. drugstore products",
  "Skincare for men who work outdoors",
  "Post-gym skincare routine",
  "How to get rid of dark circles",
  "Best face wash for oily skin",
  "Niacinamide — the underrated hero ingredient",
  "Skincare mistakes I made in my 20s",
  "How to prevent razor burn and ingrown hairs",
  "Winter skincare tips for dry skin",
  "The ordinary products ranked for men",
  "How stress affects your skin (and what to do)",
];
