import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "../.."))
from app.utils.product_formatter import format_product_for_display

def test_format_product():
    p = {"product_id": "P001", "name": "AirLight Frames", "price": 89.99, "category": "Eyeglasses"}
    result = format_product_for_display(p)
    assert "P001" in result
    assert "AirLight Frames" in result
    assert "89.99" in result
