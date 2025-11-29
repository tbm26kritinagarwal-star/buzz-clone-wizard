export interface Product {
  id: string;
  name: string;
  price: number;
  originalPrice?: number;
  image: string;
  category: string;
  badge?: string;
  description: string;
  sizes: string[];
  colors: string[];
  inStock: boolean;
}

export const products: Product[] = [
  {
    id: "1",
    name: "Premium Oversized Grey T-Shirt",
    price: 799,
    originalPrice: 1499,
    image: "/placeholder.svg",
    category: "oversized",
    badge: "Best Seller",
    description: "Ultra-comfortable oversized fit with premium cotton blend fabric. Perfect for casual everyday wear with a modern streetwear aesthetic.",
    sizes: ["S", "M", "L", "XL", "2XL"],
    colors: ["Grey", "Black", "White"],
    inStock: true,
  },
  {
    id: "2",
    name: "Anime Hero Graphic T-Shirt",
    price: 699,
    originalPrice: 1299,
    image: "/placeholder.svg",
    category: "tshirts",
    badge: "Sale",
    description: "Bold anime-inspired graphic print on premium quality cotton. Stand out with this unique design featuring your favorite characters.",
    sizes: ["S", "M", "L", "XL"],
    colors: ["Black", "Navy", "White"],
    inStock: true,
  },
  {
    id: "3",
    name: "Color Block Hoodie - Beige/White",
    price: 1499,
    originalPrice: 2499,
    image: "/placeholder.svg",
    category: "hoodies",
    badge: "New",
    description: "Stylish color-blocked design hoodie with soft fleece interior. Features adjustable drawstrings and kangaroo pocket.",
    sizes: ["M", "L", "XL", "2XL"],
    colors: ["Beige/White", "Black/Grey", "Navy/White"],
    inStock: true,
  },
  {
    id: "4",
    name: "Classic White Oversized Tee",
    price: 699,
    originalPrice: 1199,
    image: "/placeholder.svg",
    category: "oversized",
    description: "Essential wardrobe staple in pure cotton. Relaxed oversized fit perfect for layering or wearing on its own.",
    sizes: ["S", "M", "L", "XL", "2XL"],
    colors: ["White", "Black", "Grey"],
    inStock: true,
  },
  {
    id: "5",
    name: "Dragon Ball Z Graphic Tee",
    price: 799,
    originalPrice: 1499,
    image: "/placeholder.svg",
    category: "tshirts",
    badge: "Limited",
    description: "Official DBZ merchandise with high-quality print. Premium cotton fabric with vibrant colors that last.",
    sizes: ["S", "M", "L", "XL"],
    colors: ["Black", "Orange", "Blue"],
    inStock: true,
  },
  {
    id: "6",
    name: "Essential Black Hoodie",
    price: 1299,
    originalPrice: 2199,
    image: "/placeholder.svg",
    category: "hoodies",
    description: "Classic black hoodie with premium quality construction. Heavyweight fleece for maximum comfort and warmth.",
    sizes: ["M", "L", "XL", "2XL"],
    colors: ["Black", "Grey", "Navy"],
    inStock: true,
  },
  {
    id: "7",
    name: "Vintage Band T-Shirt",
    price: 899,
    originalPrice: 1599,
    image: "/placeholder.svg",
    category: "tshirts",
    description: "Retro-inspired band tee with distressed print. Soft vintage wash for authentic worn-in feel.",
    sizes: ["S", "M", "L", "XL"],
    colors: ["Black", "Grey", "Burgundy"],
    inStock: true,
  },
  {
    id: "8",
    name: "Minimalist Beige Oversized Tee",
    price: 749,
    originalPrice: 1299,
    image: "/placeholder.svg",
    category: "oversized",
    description: "Clean minimalist design in neutral beige. Perfect for creating effortless casual looks.",
    sizes: ["S", "M", "L", "XL", "2XL"],
    colors: ["Beige", "Sand", "Cream"],
    inStock: true,
  },
];
