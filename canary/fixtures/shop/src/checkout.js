import { cartTotal } from './cart.js'
import { applyDiscount } from './discount.js'
import { formatPrice } from './price.js'

export function checkoutLine(items, coupon) {
  const total = coupon ? applyDiscount(cartTotal(items), coupon.percent) : cartTotal(items)
  return `應付 ${formatPrice(total)}`
}
