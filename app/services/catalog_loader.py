import csv, json, io, logging
from app.services.vector_store import VectorStore

logger = logging.getLogger(__name__)

class CatalogLoader:
    def __init__(self):
        self.vector_store = VectorStore()

    def ingest_bytes(self, content: bytes, filename: str) -> int:
        if filename.endswith(".csv"):
            products = self._parse_csv(content)
        else:
            products = json.loads(content)
        self.vector_store.add_products(products)
        return len(products)

    def ingest_file(self, filepath: str) -> int:
        with open(filepath, "rb") as f:
            content = f.read()
        return self.ingest_bytes(content, filepath)

    def _parse_csv(self, content: bytes) -> list[dict]:
        reader = csv.DictReader(io.StringIO(content.decode("utf-8")))
        return [dict(row) for row in reader]
