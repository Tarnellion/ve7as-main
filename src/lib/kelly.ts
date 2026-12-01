/**
 * Критерий Келли: формулы калькулятора `/[lang]/tools/kelly-calculator/`.
 *
 * Лежит отдельно от страницы по той же причине, что `odds.ts`: числа из
 * примера и таблицы в тексте страницы считаются этими же функциями, а гейт
 * `scripts/verify-kelly.mjs` сверяет их с опубликованными значениями. Вторая
 * копия формул в клиентском скрипте рано или поздно разошлась бы с текстом.
 *
 * Обозначения: `p` — оценка вероятности выигрыша (0…1), `d` — десятичный
 * коэффициент, `b = d − 1` — чистая выплата на единицу ставки, `f` — доля
 * банкролла, `k` — множитель дробного Келли (0…1).
 *
 * Источники формул: J. L. Kelly (1956); приближения для роста и просадки —
 * E. O. Thorp, «The Kelly Criterion in Blackjack, Sports Betting, and the
 * Stock Market». Просадка — приближение непрерывного времени и бесконечного
 * горизонта: порядок величины, а не обещание. Страница говорит это читателю.
 */

/** Вероятность, при которой ставка выходит в ноль: 1/d. */
export function breakEven(d: number): number {
  return 1 / d;
}

/** Ожидание на единицу ставки: p·d − 1. Отрицательное — преимущества нет. */
export function edge(p: number, d: number): number {
  return p * d - 1;
}

/**
 * Полный Келли: f* = (p·d − 1)/(d − 1).
 *
 * Возвращает и отрицательные значения: решать, что с ними делать, должен
 * вызывающий. Страница показывает «ставка 0», а границу диапазона обрезает
 * нулём — и именно обрезанный ноль включает предупреждение.
 */
export function fullKelly(p: number, d: number): number {
  return (p * d - 1) / (d - 1);
}

/** Ожидаемый логарифмический рост за ставку при доле f. */
export function growth(p: number, d: number, f: number): number {
  return p * Math.log(1 + f * (d - 1)) + (1 - p) * Math.log(1 - f);
}

/**
 * Какая часть роста полного Келли остаётся при множителе k.
 *
 * Считается точно, а не по приближению 2k − k²: иначе число на странице
 * расходилось бы с живым расчётом на сотые доли процента.
 */
export function growthShare(p: number, d: number, k: number): number {
  const f = fullKelly(p, d);
  if (!(f > 0)) return 0;
  return growth(p, d, k * f) / growth(p, d, f);
}

/**
 * Вероятность когда-либо опуститься до доли x от стартового банкролла при
 * ставке в k от Келли: x^(2/k − 1). k = 1, x = 0.5 → 0.5.
 */
export function drawdown(x: number, k: number): number {
  return Math.pow(x, 2 / k - 1);
}

/**
 * Диапазон полного Келли, если оценка ошибается на ±eps.
 *
 * Нижняя граница обрезана нулём. `crossesBreakEven` — признак того, что
 * внутри собственной погрешности преимущества может не быть вовсе.
 */
export function band(p: number, d: number, eps: number): { low: number; high: number; crossesBreakEven: boolean } {
  const lowP = Math.max(0, p - eps);
  const highP = Math.min(1, p + eps);
  return {
    low: Math.max(0, fullKelly(lowP, d)),
    high: Math.max(0, fullKelly(highP, d)),
    crossesBreakEven: lowP < breakEven(d),
  };
}

/**
 * Рост при выбранной ставке, если настоящая вероятность на eps ниже оценки.
 * Отрицательный результат — ставка в среднем уменьшает банкролл.
 */
export function growthIfOverestimated(p: number, d: number, k: number, eps: number): number {
  const f = k * fullKelly(p, d);
  if (!(f > 0)) return 0;
  return growth(Math.max(0, p - eps), d, f);
}
