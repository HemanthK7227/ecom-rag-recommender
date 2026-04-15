"""CLI: ingest a product catalog CSV into ChromaDB."""
import argparse, sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from app.services.catalog_loader import CatalogLoader
from app.core.logging import setup_logging

setup_logging()

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", required=True, help="Path to CSV or JSON catalog file")
    args = parser.parse_args()
    loader = CatalogLoader()
    count = loader.ingest_file(args.input)
    print(f"Indexed {count} products from {args.input}")

if __name__ == "__main__":
    main()
