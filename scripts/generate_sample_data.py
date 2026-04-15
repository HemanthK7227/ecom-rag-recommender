"""Generate a synthetic product catalog CSV for testing."""
import csv, os, random

CATEGORIES = ["Eyeglasses", "Sunglasses", "Reading Glasses", "Sports Glasses", "Kids Glasses"]
MATERIALS = ["titanium", "acetate", "TR90", "stainless steel", "wood"]
FEATURES = ["lightweight", "UV400", "blue-light blocking", "polarized", "anti-glare", "flexible"]

def generate_products(n=100) -> list[dict]:
    products = []
    for i in range(1, n + 1):
        cat = random.choice(CATEGORIES)
        mat = random.choice(MATERIALS)
        feat = random.sample(FEATURES, k=2)
        products.append({
            "product_id": f"P{i:03d}",
            "name": f"{mat.title()} {cat[:-2] if cat.endswith('es') else cat} Model-{i}",
            "category": cat,
            "price": round(random.uniform(29.99, 299.99), 2),
            "description": f"Premium {mat} {cat.lower()} with {feat[0]} and {feat[1]} features.",
            "tags": f"{mat} {feat[0]} {feat[1]} {cat.lower()}",
            "stock": random.randint(0, 200),
            "rating": round(random.uniform(3.5, 5.0), 1),
        })
    return products

def main():
    os.makedirs("data/sample", exist_ok=True)
    products = generate_products(100)
    filepath = "data/sample/sample_products.csv"
    with open(filepath, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=products[0].keys())
        writer.writeheader()
        writer.writerows(products)
    print(f"Generated {len(products)} products → {filepath}")

if __name__ == "__main__":
    main()
