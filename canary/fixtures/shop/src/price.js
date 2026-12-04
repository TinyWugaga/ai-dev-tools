export function formatPrice(cents, currency = 'TWD') {
  return new Intl.NumberFormat('zh-TW', { style: 'currency', currency }).format(cents / 100)
}
