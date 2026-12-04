import { test } from 'node:test'
import assert from 'node:assert/strict'
import { formatPrice } from '../src/price.js'

test('formatPrice formats TWD', () => {
  assert.match(formatPrice(12000), /120/)
})
