# Shiptivity analytics — findings and product ideas

## Key findings

- Feature release date: **2 June 2018** (Kanban Board).
- Dataset coverage: **3 February 2018–1 February 2019**.
- Average DAU before release: **3.35** across 119 calendar days.
- Average DAU after release: **11.79** across 245 calendar days.
- Difference: **+8.44 DAU (+251.7%)**.
- The history table contains 486 records; 286 are actual status transitions after excluding initial card creation and priority-only edits. 162 cards have at least one actual transition.
- Most changed card: **Kutch-Mueller** (5 transitions).

**Interpretation caution:** DAU increased after the release in this dataset, but this before/after comparison alone does not prove the Kanban Board caused the increase. Seasonality, acquisition, and other product changes may also explain it.

## Three actionable feature ideas

### 1. Smart daily shipping digest
- **Hypothesis:** A concise daily summary of cards that need attention will give users a reason to return regularly.
- **Expected Impact:** More repeat visits and higher DAU, especially among users managing several shipments.
- **What the feature is:** An in-app or email digest showing overdue cards, cards newly moved to in-progress, completed shipments, and items with no recent activity.

### 2. Stale-card nudges
- **Hypothesis:** Users are more likely to reopen the app when it points to a specific task that has been idle for too long.
- **Expected Impact:** More meaningful sessions and more cards progressing from backlog to in-progress and complete.
- **What the feature is:** A configurable reminder when a card has remained in the same lane beyond a chosen period, with a one-tap link to that card.

### 3. Team handoff and activity feed
- **Hypothesis:** Clear ownership and visible updates reduce coordination friction and encourage teammates to check the board.
- **Expected Impact:** Higher team engagement, more status updates, and stronger retention for multi-user accounts.
- **What the feature is:** Assign an owner to each card and show a chronological activity feed of status changes, comments, and handoffs.

## Chart files

- `dau_before_after.svg`: daily active users across the full dataset, with the 2 June 2018 release marked.
- `status_changes_by_card.svg`: top 15 cards by actual status transitions.
