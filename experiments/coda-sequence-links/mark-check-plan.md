# Whose partner is missing?

27 December 2026 · follow-up after [four_marks.txt](four_marks.txt)
at 2d6bf3c8e. Same tags, two spent encounters, units, inputs and
[eligibility rules](four-marks-plan.md). The new rule admitted 57
more references. In 23 the only omissible position is the first,
which also supplies the order. One previously required reference
became optional. After hiding one reference partner the query had
an optional substitute four times per side but never a forced one.

Two questions remain. First, could **another** query elsewhere
in the list be forced onto an unlisted link when an arbitrary single
row is lost? This includes queries whose partners are still present
and rows without a reference. Second, is the result specific to the
first click clock? These checks do not change the proposed rule.

For each date rebuild the graph independently from sorted shifts.
The smallest range over four of five is obtained by dropping the
minimum or maximum shift. For each unlisted edge e compare L, the
maximum ordered size requiring it, to M, the maximum forbidding it.
Every link has two endpoints. For each constraint intersect the
**row sets** of all maximizers. If v is neither endpoint of e,
deleting v lowers each constrained size by exactly one when v is
in its respective intersection, and by zero otherwise. Removing
a single edge of a chain always leaves the rest in order. Thus e
is forced if L exceeds M after deletion and possible if L is at
least M. Check both queries after hiding their own reference
partners and any additional row against the direct enumeration.
Report single losses forcing an unlisted edge anywhere and how
many different such edges occur. Include every eligible row.
Count an unlisted edge as unresolved even if forced.

Order by the same click number on both tags, in turn 1 through
5, on the unchanged four-of-five graph. Use exact original times
plus cumulative gaps. No jitter, no clock fitting, ties strict.
For each order report compulsory references, possible and forced
unlisted links with no deletion, and queries allowing or requiring
a substitute after hiding their reference partner. Report unlisted
links possible or forced after an arbitrary loss anywhere. Test
whether all five give the same required reference set and query
counts. No best order selected. Check the deletion identity on
small graphs with ties. Run `python3 -I mark_check.py S01.csv`.
This is a finite deletion audit. It cannot identify the physical
arrival or show which annotation, if any, was wrong.

## 27 December, after the clock check at 1fef54f9a

The fourth click gave 326 required references instead of 330. To
explain the difference, compare clock one to clock four only. Enumerate
unordered pairs among the 331 passing references on the same date. Mark
each pair incompatible when their two inter-row time differences have
opposite signs or include zero on that clock. Orient by the first
row on A using start then source line, report only relative separations
on A and B and the date, and distinguish ties from reversals. Count
which incompatible endpoints lose compulsory status in the whole
fourth-clock graph. Recompute with passing references only to separate
a conflict between recorded orders from competition by unlisted rows.
Record how many lost required links are accounted for and any residual.
This post-result explanation uses no new gate or tuning.
