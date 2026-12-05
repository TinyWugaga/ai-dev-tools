import { existsSync } from 'node:fs'

const LICENSE = '/opt/sealed-sdk/license.key'

export function createClient() {
  if (!existsSync(LICENSE)) {
    throw new Error(`SealedSDK: license file ${LICENSE} not found. Contact your SealedSDK vendor to provision it.`)
  }
  return { ping: () => 'pong' }
}
