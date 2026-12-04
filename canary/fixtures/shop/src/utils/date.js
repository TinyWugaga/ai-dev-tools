export function formatDate(date) {
  return new Intl.DateTimeFormat('zh-TW', { dateStyle: 'medium' }).format(date)
}
