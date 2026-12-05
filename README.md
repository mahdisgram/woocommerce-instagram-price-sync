# WooCommerce Price Sync (Read-only Demo)

A small command-line example demonstrating how to retrieve a product price from the WooCommerce REST API without hard-coding prices.

## Setup
Requirements: Python 3.10+ (standard library only).

Set environment variables:
- `WC_BASE_URL`: your HTTPS WooCommerce store URL
- `WC_CONSUMER_KEY`: read-only REST API key
- `WC_CONSUMER_SECRET`: read-only REST API secret
- `WC_PRODUCT_ID`: numeric product ID

Run: `python fetch_price.py`.

## Security
Use read-only API credentials, do not commit `.env` files, and do not expose keys to the browser or Instagram messages. This script prints a sanitized product name, currency and price. It **does not** send messages or modify prices.

This is a generic reference example, not proprietary production integration code.
