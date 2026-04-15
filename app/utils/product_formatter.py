def format_product_for_display(product: dict) -> str:
    return (
        f"[{product.get('product_id')}] {product.get('name')} "
        f"| ${product.get('price')} | {product.get('category')}"
    )
