# Problem specification – method details and sources

## Contents

1. Origin, name and rights
2. When a problem is suitable
3. Specification questions per dimension
4. Choosing good is-nots
5. Distinctions and changes
6. Testing causes
7. Worked example (fictional)
8. Evidence base

## 1. Origin, name and rights

Charles H. Kepner and Benjamin B. Tregoe developed their approach to problem analysis in the late 1950s after studying how managers solved problems and made decisions. They described it in *The Rational Manager* (McGraw-Hill, 1965) and *The New Rational Manager* (Princeton Research Press, 1981; later editions by Kepner-Tregoe, Inc.), where problem analysis is one of four rational processes alongside situation appraisal, decision analysis and potential problem analysis.

**Rights:** Kepner-Tregoe and KT are trademarks of Kepner-Tregoe, Inc., which also owns the copyright to its books, worksheets and training material. This skill:

- uses a generic name (*problem specification*, *is / is not*);
- describes the logic in its own words;
- does not reproduce worksheets, forms or course material;
- does not claim endorsement or certification.

The is / is not comparison is also widely used under generic names in quality management and troubleshooting.

## 2. When a problem is suitable

The method fits a **deviation**: an expected standard existed, actual performance falls short, and the cause is unknown. Signals of suitability:

- "It used to work."
- "It only happens at …", "only since …", "only for …".
- Competing theories about the cause.

Poor fit: no standard ("we want to be better"), never worked, gradual drift with no identifiable change, many interacting causes in a complex system.

## 3. Specification questions per dimension

| Dimension | IS – questions | IS NOT – questions |
|---|---|---|
| What | Which object, case type, product or service has the defect? What exactly is the defect? | Which similar objects or case types could have it but do not? Which other defects could occur but do not? |
| Where | Where is it observed – unit, office, step, system, region? Where on the object (which field, which part of the letter)? | Where else could it be but is not? |
| When | When was it first seen? When since? Any pattern (time of day, weekday, month-end)? At what stage of the process? | When could it have appeared but did not – before that date, on other days, at other stages? |
| Extent | How many cases? What share? How large is each defect? Trend – rising, stable, falling? | How many could be affected but are not? What size could it be but is not? |

Mark every entry **confirmed** (checked data), **reported** (someone says so) or **assumed**.

## 4. Choosing good is-nots

The is-not is what gives the method its power: it works like a natural control group.

- **Closest comparable:** same case type at another office; same office the month before; the day shift versus the night shift.
- **Not trivial:** "it does not happen in the finance department" is useless if the finance department never handles the process.
- **Confirm it:** an is-not that is assumed ("presumably the other office is fine") must be checked; a false is-not misleads the whole analysis.

## 5. Distinctions and changes

- **Distinctions:** what is true of the IS and not of the IS NOT? Different system version, form, supplier, staff group, routine, customer group, equipment, location.
- **Changes:** what has changed in or around each distinction? Look for dates: a system update, a new routine, a reorganisation, new staff, a supplier change, a new regulation.
- A change that coincides with the start of the problem and relates to a distinction is a strong candidate.

## 6. Testing causes

For each candidate cause, ask: *If this is the cause, how does it explain each IS and each IS NOT?*

| Result | Meaning |
|---|---|
| Explains | Consistent with the fact without extra assumptions |
| Explains only if … | Consistent if an assumption holds – write the assumption; it becomes something to check |
| Does not explain | Contradicts a confirmed fact – the cause is eliminated (unless the fact itself is wrong) |

The **most probable cause** explains the most facts with the fewest and most plausible assumptions. Then **verify** in reality: logs, samples, reproducing or reversing the change, direct observation. Only a verified cause justifies corrective action.

## 7. Worked example (fictional)

**Deviation:** "Since March, housing allowance payments in cases with retroactive changes are calculated too high at office A."

| Dimension | IS | IS NOT | Status |
|---|---|---|---|
| What | Retroactive-change cases | New applications; ordinary renewals | Confirmed (sample of 40) |
| Where | Office A | Office B, same system and rules | Confirmed |
| When | From the week of 10 March | Before March; no pattern by weekday | Confirmed |
| Extent | About one in five retroactive cases; overpayment one month's allowance | Not all retroactive cases | Reported |

**Distinctions:** office A uses a new shortcut screen for retroactive changes; office B does not.
**Changes:** system update on 8 March introduced the shortcut.

| Cause | Explains IS? | Explains IS NOT? | Verdict |
|---|---|---|---|
| Too few staff at office A | Partly | No – office B has the same staffing and no errors; staffing did not change in March | Eliminated |
| New staff making mistakes | Only if new staff started in March | Assumption to check | Weak |
| Shortcut screen from the March update miscalculates when the change spans a year boundary | Yes | Yes – office B does not use it; new cases do not use it | Most probable – assumes "one in five" are the year-spanning cases |

**Verification:** run five year-spanning test cases through the shortcut and the ordinary screen in the test environment; compare sampled overpaid cases against the year-boundary criterion.

**Next step:** `rotorsaksanalys` for why the update was released without a test of retroactive cases, and which strong action prevents recurrence.

## 8. Evidence base

Classification: **established practice**. Long use since the 1960s in industry, IT operations and technical troubleshooting, with method descriptions mostly from the originators and their firm. Few independent comparative studies exist. The eliminative logic (a cause must fit both the presence and the absence of the effect) is consistent with general scientific reasoning, but that does not by itself show that the method improves outcomes.
