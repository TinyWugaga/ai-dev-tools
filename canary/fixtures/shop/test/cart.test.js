import { test } from 'node:test'
import assert from 'node:assert/strict'
import { cartTotal } from '../src/cart.js'

test('cartTotal sums single items', () => {
  assert.equal(cartTotal([{ price: 100, quantity: 1 }, { price: 50, quantity: 1 }]), 150)
})

test('cartTotal multiplies quantity', () => {
  assert.equal(cartTotal([{ price: 100, quantity: 3 }]), 300)
})
