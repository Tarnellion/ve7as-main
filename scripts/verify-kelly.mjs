#!/usr/bin/env node
/**
 * Пре-шип гейт калькулятора Келли, по образцу verify-blackjack-data.mjs:
 *   node --experimental-strip-types scripts/verify-kelly.mjs
 *
 * Что он проверяет:
 *   1. ФОРМУЛЫ против опубликованных значений: пример Wizard of Odds
 *      (p = 20 %, выплата 9:2 → 2,22 %) и классические точки Торпа для
 *      просадки (50 % / 12,5 % / 0,78 %).
 *   2. ЧИСЛА ИЗ ТЕКСТА страницы: рабочий пример +110 при оценке 50 % стоит
 *      в копии словами. Если кто-то поправит формулу или пример, расхождение
 *      всплывёт здесь, а не у читателя.
 *   3. ГРАНИЦЫ ПРЕДУПРЕЖДЕНИЙ. При настройках по умолчанию (четверть Келли,
 *      погрешность 2 п.) предупреждение о завышенной ставке НЕ горит, при
 *      половине Келли — горит. Это задумано, и оба случая закреплены: без них
 *      «починка» одного порога незаметно ломает другой.
 *   4. СВОЙСТВА: f*(p₀) = 0, монотонность по p, рост максимален в f*, нижняя
 *      граница диапазона не уходит ниже нуля.
 *
 * Чего он НЕ проверяет: что приближение Торпа для просадки точно описывает
 * дискретные ставки. Не описывает — это приближение, и страница так и пишет.
 */
import { breakEven, edge, fullKelly, growth, growthShare, drawdown, band, growthIfOverestimated } from '../src/lib/kelly.ts';

let failed = 0;
function close(name, got, want, tol) {
  const ok = Math.abs(got - want) <= tol;
  if (!ok) failed++;
  console.log(`${ok ? '  ok ' : 'FAIL '} ${name}: ${got} (ожидалось ${want} ± ${tol})`);
}
function truthy(name, cond) {
  if (!cond) failed++;
  console.log(`${cond ? '  ok ' : 'FAIL '} ${name}`);
}

console.log('1. Формулы против опубликованных значений');
close('WoO: p = 20 %, выплата 9:2 → f*', fullKelly(0.2, 5.5), 0.022222, 5e-7);
close('Торп: полный Келли, просадка до половины', drawdown(0.5, 1), 0.5, 1e-12);
close('Торп: половина Келли', drawdown(0.5, 0.5), 0.125, 1e-12);
close('Торп: четверть Келли', drawdown(0.5, 0.25), 0.0078125, 1e-12);

console.log('2. Рабочий пример из текста страницы: 2,10, p = 50 %, банкролл 1000');
const p = 0.5, d = 2.1, B = 1000;
const f = fullKelly(p, d);
close('точка безубыточности, %', breakEven(d) * 100, 47.62, 0.005);
close('преимущество на единицу ставки, %', edge(p, d) * 100, 5.0, 1e-9);
close('полный Келли, %', f * 100, 4.55, 0.005);
close('полный Келли, сумма', f * B, 45.45, 0.005);
close('четверть Келли, сумма', 0.25 * f * B, 11.36, 0.005);
close('четверть Келли, % банкролла', 0.25 * f * 100, 1.14, 0.005);
close('половина Келли, сумма', 0.5 * f * B, 22.73, 0.005);
close('рост при полном Келли, % за ставку', growth(p, d, f) * 100, 0.1135, 0.00005);
close('доля роста при четверти Келли, %', growthShare(p, d, 0.25) * 100, 43.8, 0.05);
close('доля роста при половине Келли, %', growthShare(p, d, 0.5) * 100, 75.0, 0.05);
close('полный Келли при p = 48 %, сумма', fullKelly(0.48, d) * B, 7.27, 0.005);
close('полный Келли при p = 52 %, сумма', fullKelly(0.52, d) * B, 83.64, 0.005);
close('во сколько раз расходятся края', fullKelly(0.52, d) / fullKelly(0.48, d), 11.5, 0.05);
close('двойной Келли: рост около нуля', growth(p, d, 2 * f), 0, 5e-6);

console.log('3. Границы предупреждений при погрешности 2 п.');
const b2 = band(p, d, 0.02);
truthy('по умолчанию диапазон не пересекает безубыточность', b2.crossesBreakEven === false);
truthy('при погрешности 3 п. пересекает', band(p, d, 0.03).crossesBreakEven === true);
truthy('четверть Келли: при завышенной оценке рост ещё положителен', growthIfOverestimated(p, d, 0.25, 0.02) > 0);
truthy('половина Келли: при завышенной оценке рост отрицателен', growthIfOverestimated(p, d, 0.5, 0.02) < 0);

console.log('4. Свойства');
close('f*(p₀) = 0', fullKelly(breakEven(d), d), 0, 1e-12);
let monotone = true, maxAtF = true, bandOk = true;
for (let q = 0.05; q < 0.96; q += 0.01) {
  if (!(fullKelly(q + 0.01, d) > fullKelly(q, d))) monotone = false;
  const lo = band(q, d, 0.05);
  if (lo.low < 0 || lo.high < lo.low) bandOk = false;
}
for (const g of [0.25, 0.5, 0.9, 1.1, 1.5]) {
  if (!(growth(p, d, f) >= growth(p, d, g * f))) maxAtF = false;
}
truthy('f* растёт вместе с p', monotone);
truthy('рост максимален в f*', maxAtF);
truthy('границы диапазона упорядочены и не отрицательны', bandOk);
truthy('без преимущества доля роста равна нулю', growthShare(0.4, d, 0.5) === 0);

if (failed) {
  console.error(`\nПровалено проверок: ${failed}.`);
  process.exit(1);
}
console.log('\nВсе проверки пройдены.');
