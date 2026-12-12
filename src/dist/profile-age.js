const brazilDate = new Intl.DateTimeFormat("en", {
  timeZone: "America/Sao_Paulo",
  calendar: "gregory",
  numberingSystem: "latn",
  year: "numeric",
  month: "numeric",
  day: "numeric",
});

export function profileAge(now = new Date()) {
  const parts = Object.fromEntries(brazilDate.formatToParts(now).map(({ type, value }) => [type, Number(value)]));
  const { year, month, day } = parts;
  const birthdayHasPassed = month > 1 || (month === 1 && day >= 21);
  return year - 2003 - (birthdayHasPassed ? 0 : 1);
}
