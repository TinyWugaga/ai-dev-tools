import { createClient } from './vendor/sealed-sdk/index.js'

export function healthCheck() {
  return createClient().ping()
}
