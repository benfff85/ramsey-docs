# ILS kick breaks the 25,840 floor (25,835)

> **Finished** · 2026-07-19 to 2026-07-20 · [Working notes, 2026](README.md) · [Home](../../README.md)
>
> **In short:** Iterated local search on campaign 10: an x4 kick of 120 pairs escaped the basin and set 25,835 (graph 26922), the first result below 25,840. Not a witness, since it is not 0.
>
> *Kept as written: “now”, “running” and “open” below mean then.*

**Phase-2 Iterated Local Search ("perturbation kick") went live on campaign 10 (M4 fleet) 2026-07-19 ~01:18Z and on 2026-07-20 ~14:33Z produced the FIRST sub-25,840 result in the whole program: new all-time best 25,835 (graph 26922, 282v/k8, source EXHAUSTIVE), 5 below the long-unbeaten 25,840 floor.**

**Mechanism (QM `StageProgressionMonitor`, env-configured `PERTURBATION_*`):** when a campaign goes `PERTURBATION_WALL_STAGES=500` stages since the *last kick* (NOT since last improvement — see [[perturbation-wall-semantics]] if written) with no new *global* min, kick the campaign's incumbent (min) graph by N balance-preserving edge-pair flips (flip N red→blue AND N blue→red), stamp its clique count via a Java `CliqueCounter` port, and restart descent from it. Strength escalates on consecutive fruitless kicks: x1→x2→x3→x4 = 30/60/90/120 pairs, `PERTURBATION_ESCALATION_CAP=4`. Kick-tracking (`lastKickStageId`, `fruitlessKicks`) is IN-MEMORY only → a QM restart re-kicks a walled campaign immediately at x1 (harmless, always kicks from the DB incumbent). Check freq 60s.

**The run (all kicks from incumbent graph 8644 @ 25,840):**
- kick #1 (x1, 30 pairs) → scrambled to 72,792 → re-descended, floored ~26,005
- kick #2 (x2, 60) → 121,889 → ~26,011
- kick #3 (x3, 90) → 166,875 → 25,985 (first below 26,000)
- kick #4 (x4, 120) → 212,153 → trended 26,031→25,999→25,953→**25,835 = BROKE 25,840**
- Kicks 1-3 stayed trapped in tight ~26k local basins (stddev ~6, never <25,914); the initial Paley descent's basin is wider (stddev ~25, reached 25,840). Escalation to max finally escaped.

**CRITICAL CAVEAT: 25,835 is NOT a witness.** 25,835 monochromatic 8-cliques ≠ 0, so R(8,8) ≥ 283 is NOT proven — this is an incremental new best (−5), not a solution. But it's the first time ANY method beat 25,840 (per [[reference_r88_literature]] / multiseed program: NONE of 7 basins or single-flip/SA/tabu/VDS/~1.1M MaxSAT windows ever went below 25,840). Validates ILS: escalating balance-preserving kicks CAN escape the incumbent basin. Finding a new min resets kick-tracking (escalation→x1, future kicks launch from new incumbent 26922). Search reopened — let it keep kicking/descending.

**Infra shipped alongside (PR #19 `feature/fleet-ui`, NOT merged as of 07-20):** UI Perturbation(ILS) panel (kicks/incumbent/basin-floor/next-kick countdown, all derived client-side in `ils.ts`), offset-log kick-epoch overlay chart (each kick a colored series re-based to x=0 stages-since-kick), HTTP gzip on ramsey-ui-rest (`server.compression`, 1.1MB progression → ~160KB). Fleet abstraction (single campaign-agnostic QM, `fleet` table platform→campaign, derived campaign.status) deployed to M4. Campaigns 3 (benchmark) and 16 (opt_3, banked 26,821) marked INACTIVE 07-19/20 to keep focus on 10. See [[project_fleet_abstraction]], [[project_construction_finding]].
