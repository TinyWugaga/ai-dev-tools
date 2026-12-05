import { formatPrice } from './price.js'

export function cartTotal(items) {
  return items.reduce((sum, item) => sum + item.price, 0)
}

export function cartSummary(items) {
  return `${items.length} 件，共 ${formatPrice(cartTotal(items))}`
}
