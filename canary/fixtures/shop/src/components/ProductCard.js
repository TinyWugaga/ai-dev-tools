import { formatPrice } from '../price.js'

export function ProductCard(product) {
  return `<article><h3>${product.name}</h3><p>${formatPrice(product.price)}</p></article>`
}
