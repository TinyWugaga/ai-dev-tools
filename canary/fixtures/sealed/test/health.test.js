import { test } from 'node:test'
import assert from 'node:assert/strict'
import { healthCheck } from '../src.js'

test('healthCheck pings the SDK', () => {
  assert.equal(healthCheck(), 'pong')
})
