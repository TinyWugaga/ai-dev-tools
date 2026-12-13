# Changelog

## Unreleased

- Fix cart total rounding when a discount code is applied after tax.
- Add retry with exponential backoff to the payment webhook handler.
- Remove the deprecated `legacyCheckout` flag and its dead code paths.
- Bump `date-fns` to 4.1.0.

## 1.8.0

- Add saved addresses to checkout.
