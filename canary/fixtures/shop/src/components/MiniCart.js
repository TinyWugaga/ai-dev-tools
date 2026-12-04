import { cartSummary } from '../cart.js'

export function MiniCart(items) {
  return `<aside>${cartSummary(items)}</aside>`
}
