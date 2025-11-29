import { Header } from "@/components/Header";
import { CategoryCard } from "@/components/CategoryCard";
import { ProductCard } from "@/components/ProductCard";
import { Button } from "@/components/ui/button";
import { products } from "@/data/products";
import oversizedHero from "@/assets/oversized-hero.jpg";
import tshirtHero from "@/assets/tshirt-hero.jpg";
import hoodieHero from "@/assets/hoodie-hero.jpg";

const Index = () => {
  const featuredProducts = products.slice(0, 4);

  return (
    <div className="min-h-screen bg-background">
      <Header />
      
      {/* Hero Banner */}
      <section className="relative h-[500px] bg-gradient-to-r from-primary to-accent overflow-hidden">
        <div className="absolute inset-0 bg-[url('/noise.png')] opacity-10" />
        <div className="container mx-auto px-4 h-full flex items-center">
          <div className="max-w-2xl text-white animate-in fade-in slide-in-from-left duration-700">
            <h1 className="text-5xl md:text-7xl font-bold mb-4">
              Limited Time Deals
            </h1>
            <p className="text-xl md:text-2xl mb-8 text-white/90">
              Up to 50% off everything!
            </p>
            <Button size="lg" variant="hero" className="text-lg px-8 py-6">
              Shop Now
            </Button>
          </div>
        </div>
      </section>

      {/* Category Cards */}
      <section className="container mx-auto px-4 py-16">
        <div className="grid grid-cols-1 md:grid-cols-3 gap-6 animate-in fade-in slide-in-from-bottom duration-700">
          <CategoryCard
            title="Oversized T-Shirts"
            image={oversizedHero}
            link="/shop?category=oversized"
          />
          <CategoryCard
            title="T Shirts"
            image={tshirtHero}
            link="/shop?category=tshirts"
          />
          <CategoryCard
            title="Hoodies"
            image={hoodieHero}
            link="/shop?category=hoodies"
          />
        </div>
      </section>

      {/* Featured Products */}
      <section className="container mx-auto px-4 py-16">
        <div className="flex items-center justify-between mb-8">
          <h2 className="text-3xl md:text-4xl font-bold">Trending Now</h2>
          <Button variant="outline" asChild>
            <a href="/shop">View All</a>
          </Button>
        </div>
        
        <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-6 animate-in fade-in duration-700">
          {featuredProducts.map((product) => (
            <ProductCard key={product.id} {...product} />
          ))}
        </div>
      </section>

      {/* Footer */}
      <footer className="border-t border-border bg-secondary/50 mt-16">
        <div className="container mx-auto px-4 py-12">
          <div className="grid grid-cols-1 md:grid-cols-4 gap-8">
            <div>
              <h3 className="font-bold text-lg mb-4 text-primary">BUZZINGA</h3>
              <p className="text-sm text-muted-foreground">
                Your destination for premium streetwear and casual fashion.
              </p>
            </div>
            <div>
              <h4 className="font-semibold mb-4">Shop</h4>
              <ul className="space-y-2 text-sm text-muted-foreground">
                <li><a href="/shop?category=oversized" className="hover:text-primary">Oversized T-Shirts</a></li>
                <li><a href="/shop?category=tshirts" className="hover:text-primary">T-Shirts</a></li>
                <li><a href="/shop?category=hoodies" className="hover:text-primary">Hoodies</a></li>
              </ul>
            </div>
            <div>
              <h4 className="font-semibold mb-4">Support</h4>
              <ul className="space-y-2 text-sm text-muted-foreground">
                <li><a href="/contact" className="hover:text-primary">Contact Us</a></li>
                <li><a href="#" className="hover:text-primary">Shipping Info</a></li>
                <li><a href="#" className="hover:text-primary">Returns</a></li>
              </ul>
            </div>
            <div>
              <h4 className="font-semibold mb-4">Follow Us</h4>
              <ul className="space-y-2 text-sm text-muted-foreground">
                <li><a href="#" className="hover:text-primary">Instagram</a></li>
                <li><a href="#" className="hover:text-primary">Facebook</a></li>
                <li><a href="#" className="hover:text-primary">Twitter</a></li>
              </ul>
            </div>
          </div>
          <div className="border-t border-border mt-8 pt-8 text-center text-sm text-muted-foreground">
            <p>&copy; 2024 Buzzinga. All rights reserved.</p>
          </div>
        </div>
      </footer>
    </div>
  );
};

export default Index;
