"""Read a WooCommerce product price through its REST API.

Standard-library-only demo. Credentials stay in environment variables.
"""
import base64
import json
import os
from urllib.parse import urlparse
from urllib.request import Request, urlopen


def main():
    base = os.environ["WC_BASE_URL"].rstrip("/")
    parsed = urlparse(base)
    if parsed.scheme != "https" or not parsed.netloc or parsed.username or parsed.password:
        raise ValueError("WC_BASE_URL must be an HTTPS URL without embedded credentials")
    product_id = int(os.environ["WC_PRODUCT_ID"])
    if product_id <= 0:
        raise ValueError("WC_PRODUCT_ID must be positive")
    key = os.environ["WC_CONSUMER_KEY"]
    secret = os.environ["WC_CONSUMER_SECRET"]
    token = base64.b64encode(f"{key}:{secret}".encode()).decode()
    request = Request(
        f"{base}/wp-json/wc/v3/products/{product_id}",
        headers={"Authorization": f"Basic {token}", "Accept": "application/json"},
    )
    with urlopen(request, timeout=15) as response:
        product = json.load(response)
    print(json.dumps({
        "id": product.get("id"),
        "name": product.get("name"),
        "price": product.get("price"),
        "currency": "Store-configured currency",
    }, ensure_ascii=False))


if __name__ == "__main__":
    main()
