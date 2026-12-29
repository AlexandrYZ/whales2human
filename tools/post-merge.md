# Comments after merge

The [daily review](../REVIEW.md#comments-after-merge) covers open work.
This report also finds discussions that start or continue after a PR merges.
Any contributor can check a result and [take up a correction](../CONTRIBUTING.md#after-a-pr-merges).

## Run the report

Open the latest successful [Comments after merge](https://github.com/DenisSergeevitch/whales2human/actions/workflows/post-merge.yml)
run and read its summary. The upstream workflow runs on main at 18:17 UTC
each day and supports manual runs on main. It has read access only.
It posts no comments, opens no issues and makes no review decisions.

From the repository root with Python 3.11+ and the GitHub CLI signed in
to github.com with read access, run

```sh
python3 -I tools/post_merge.py
python3 -I tools/post_merge.py --since 2026-12-29
```

The default starts three days ago at 00:00 UTC. Consecutive reports
overlap. If reviews were missed, use the date of the last completed
review and check from there. Retry a failed scan with the same date.
Only issues and PRs persist in the work queue beyond the window.

## Read the rows

- Follow the comment link and check the claim against current main.
  **Check** means the scan found no exact reference. Search for work
  under the same track or source before opening anything.
- A reference only means another issue or PR description contains that
  comment URL. It could quote a counterexample, be a duplicate or have
  closed without a fix. Check the actual outcome. A casual reply needs
  no action. Keep the report for an unresolved problem open.
- Where useful, maintainers can label the issue `post-merge` and use
  `needs-reproduction` or `confirmed`, then label the fix `correction`.
  Labels are optional and the scan does not depend on them.

The script reads all pages of the repository's [conversation comments](https://docs.github.com/en/rest/issues/comments#list-issue-comments-for-a-repository),
[inline comments](https://docs.github.com/en/rest/pulls/comments#list-review-comments-in-a-repository)
and [issues including PRs](https://docs.github.com/en/rest/issues/issues#list-repository-issues)
updated in the window. It compares creation time strictly with the PR's
merge time. Edits to older comments, ties within one second, review
summaries and closed unmerged PRs are excluded. It deduplicates by PR
and comment anchor. It only checks references in descriptions in the
same repository, so a link in a reply or a bare PR number can be missed.
Rows remain visible even with references. The summary contains timestamps,
numbers, states and links, without user-supplied prose.

## Check the report

Run `python3 -I tools/test_post_merge.py` offline. For a live example,
use the dated command above. Look for [the shared-click report on #2698](https://github.com/DenisSergeevitch/whales2human/pull/2698#issuecomment-8181183293).
The PR merged December 24. The comment arrived December 29. Both
[#4913](https://github.com/DenisSergeevitch/whales2human/pull/4913) and
[#4958](https://github.com/DenisSergeevitch/whales2human/issues/4958)
linked it at the time of the check. Only the former proposed a detector
change. Live references can change as descriptions are edited.
