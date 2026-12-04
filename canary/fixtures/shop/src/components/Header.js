export function Header(user) {
  return `<header><a href="/">Shop</a><span>${user ? user.name : '登入'}</span></header>`
}
