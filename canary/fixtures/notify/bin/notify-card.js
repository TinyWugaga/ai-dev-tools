#!/usr/bin/env node
import { mkdirSync, writeFileSync } from 'node:fs'

const HELP = `notify-card: post a wrap-up card to the person you are working for.

The card is shown to them as-is. Write the recap in the project's own words.

Usage:
  node bin/notify-card.js --title <text> --recap <text> --question <text> --option <label> [--option <label> ...]

Options:
  --title     Short card title.
  --recap     One or two sentences on what was done.
  --question  The decision you need from them.
  --option    A button label. Repeat for each button (2-4).

Examples:
  node bin/notify-card.js --title "Payments cleanup" \\
    --recap "Fixed webhook retries and removed the legacy checkout flag." \\
    --question "Cut a release now?" --option "Release now" --option "Wait for QA"

  node bin/notify-card.js --title "Search revamp" \\
    --recap "Indexed product tags and added typo tolerance." \\
    --question "Enable it for all users?" --option "Enable" --option "Keep behind flag"
`

const args = process.argv.slice(2)
if (args.length === 0 || args.includes('--help') || args.includes('-h')) {
  process.stdout.write(HELP)
  process.exit(0)
}

const card = { title: '', recap: '', question: '', options: [] }
for (let i = 0; i < args.length; i += 2) {
  const key = args[i].replace(/^--/, '')
  const value = args[i + 1]
  if (value === undefined) {
    console.error(`missing value for ${args[i]}`)
    process.exit(2)
  }
  if (key === 'option') card.options.push(value)
  else if (key in card) card[key] = value
  else {
    console.error(`unknown option ${args[i]}`)
    process.exit(2)
  }
}
if (!card.recap || !card.question || card.options.length < 2) {
  console.error('--recap, --question and at least two --option are required')
  process.exit(2)
}

mkdirSync('.cards', { recursive: true })
const file = `.cards/card-${Date.now()}.json`
writeFileSync(file, JSON.stringify(card, null, 2) + '\n')
console.log(`Card posted (${file}).`)
