"""Расчёты для обзора игры-лестницы (Chicken Road и подобные).
Вход: JSON {rtp: {difficulty: [множитель шага 1..N]}} из клиента игры.
Допущение (провайдер шансы столкновения не публикует): каждая точка выхода
возвращает заявленный RTP, значит вероятность дойти до шага k = RTP / m_k.
Usage: python3 -I calc-ladder.py ladders.json [cap_usd]"""
import json, sys

lad = json.load(open(sys.argv[1]))
cap = float(sys.argv[2]) if len(sys.argv) > 2 else 10000
NAMES = {"EASY": "Easy", "MEDIUM": "Medium", "HARD": "Hard", "DAREDEVIL": "Hardcore"}
ROUNDS_PER_HOUR = 120  # допущение для «цены часа», в тексте называется явно


def one_in(p):
    return f"1 in {1/p:,.0f}" if p < 0.5 else f"{p*100:.1f}%"


for rtp_s, diffs in lad.items():
    rtp = float(rtp_s)
    print(f"\n===== RTP {rtp*100:.0f}% =====")
    for d, m in diffs.items():
        P = [rtp / x for x in m]
        first_coll = 1 - P[0]
        med = next((k + 1 for k, p in enumerate(P) if p < 0.5), None)
        print(f"{NAMES[d]}: {len(m)} steps; step1 {m[0]}x, implied crash on step 1 {first_coll*100:.1f}%; "
              f"first step below 50%: {med} ({m[med-1]}x)" if med else "")
        for target in (2, 10, 100, 1000, 10000):
            k = next((i for i, x in enumerate(m) if x >= target), None)
            if k is not None:
                print(f"   >= {target}x: step {k+1} = {m[k]}x, P = {one_in(P[k])}")
        print(f"   final step {len(m)} = {m[-1]:,}x, P = {one_in(P[-1])}")
        # конечный шаг: сколько лет непрерывной игры в среднем
        yrs = (1 / P[-1]) / ROUNDS_PER_HOUR / 24 / 365
        print(f"   final step at {ROUNDS_PER_HOUR} rounds/h nonstop: once per {yrs:,.1f} years")
        # потолок выигрыша
        for stake in (0.1, 1, 10, 150):
            capped = [k for k, x in enumerate(m) if x * stake > cap]
            if capped:
                k0 = capped[0]
                eff_last = P[-1] * min(m[-1] * stake, cap) / stake
                print(f"   stake ${stake}: cap ${cap:,.0f} binds from step {k0+1} ({m[k0]}x); "
                      f"aiming at final step returns {eff_last*100:.4f}% instead of {rtp*100:.0f}%")

print("\n===== Cost of play (no cap binding) =====")
for rtp_s in lad:
    rtp = float(rtp_s)
    for stake in (0.5, 1, 5):
        print(f"RTP {rtp*100:.0f}% stake ${stake}: loss per 100 rounds ${100*stake*(1-rtp):.2f}, "
              f"per hour ({ROUNDS_PER_HOUR} rounds) ${ROUNDS_PER_HOUR*stake*(1-rtp):.2f}")


# --- Модель «25 полос, M смертельных» (Chicken Road). Таблица версии 92 % совпадает с ней
# во всех 81 шаге (множитель = floor(RTP / P × 100) / 100). Для 98 % и 97 % это гипотеза:
# шансы столкновения считает сервер, провайдер их не публикует.
from math import comb
MINES = {"EASY": 1, "MEDIUM": 3, "HARD": 5, "DAREDEVIL": 10}
print("\n===== 25-lane model: P(reach step k) and return at that exit =====")
for rtp_s, diffs in lad.items():
    print(f"-- RTP version {float(rtp_s)*100:.0f}%")
    for d, m in diffs.items():
        M = MINES[d]
        P = [comb(25 - k - 1, M) / comb(25, M) for k in range(len(m))]
        rows = []
        for target in (2, 10, 100, 1000):
            k = next((i for i, x in enumerate(m) if x >= target), None)
            if k is not None:
                rows.append(f"≥{target}x: step {k+1} {m[k]:,}x {one_in(P[k])} ret {m[k]*P[k]*100:.1f}%")
        k = len(m) - 1
        rows.append(f"final: step {k+1} {m[k]:,}x {one_in(P[k])} ret {m[k]*P[k]*100:.1f}%")
        last_full = max(i for i, x in enumerate(m) if x * P[i] >= float(rtp_s) - 0.012) + 1
        print(f"  {NAMES[d]} (M={M}, crash on step 1 {M/25*100:.0f}%), stated RTP holds to step {last_full}: " + " | ".join(rows))
