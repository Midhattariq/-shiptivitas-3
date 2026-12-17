"""Shiptivitas analytics SQL queries for the Forage submission.

The SQL below contains the queries used to generate the DAU and card-status
change graphs. It is preserved as SQL text inside this Python-compatible file.
"""

SQL_QUERIES = r"""
-- Shiptivity analytics: release date 2018-06-02 (Kanban Board)
-- Timestamps are Unix seconds; SQLite's 'unixepoch' modifier converts them to UTC dates.

-- PART 1A: Daily active users (distinct users with at least one login each day).
-- The recursive calendar includes zero-login days so the daily averages are not inflated.
WITH RECURSIVE
bounds AS (
    SELECT date(MIN(login_timestamp), 'unixepoch') AS first_day,
           date(MAX(login_timestamp), 'unixepoch') AS last_day
    FROM login_history
),
calendar(day) AS (
    SELECT first_day FROM bounds
    UNION ALL
    SELECT date(day, '+1 day')
    FROM calendar, bounds
    WHERE day < bounds.last_day
),
daily_active_users AS (
    SELECT date(login_timestamp, 'unixepoch') AS day,
           COUNT(DISTINCT user_id) AS dau
    FROM login_history
    GROUP BY date(login_timestamp, 'unixepoch')
)
SELECT calendar.day AS day,
       COALESCE(daily_active_users.dau, 0) AS daily_active_users,
       CASE WHEN calendar.day < '2018-06-02'
            THEN 'Before Kanban release'
            ELSE 'After Kanban release'
       END AS release_period
FROM calendar
LEFT JOIN daily_active_users ON daily_active_users.day = calendar.day
ORDER BY calendar.day;

-- PART 1B: Average DAU across every calendar day in each period.
WITH RECURSIVE
bounds AS (
    SELECT date(MIN(login_timestamp), 'unixepoch') AS first_day,
           date(MAX(login_timestamp), 'unixepoch') AS last_day
    FROM login_history
),
calendar(day) AS (
    SELECT first_day FROM bounds
    UNION ALL
    SELECT date(day, '+1 day')
    FROM calendar, bounds
    WHERE day < bounds.last_day
),
daily_active_users AS (
    SELECT date(login_timestamp, 'unixepoch') AS day,
           COUNT(DISTINCT user_id) AS dau
    FROM login_history
    GROUP BY date(login_timestamp, 'unixepoch')
)
SELECT CASE WHEN calendar.day < '2018-06-02'
            THEN 'Before Kanban release'
            ELSE 'After Kanban release'
       END AS release_period,
       COUNT(*) AS calendar_days,
       ROUND(AVG(COALESCE(daily_active_users.dau, 0)), 2) AS average_dau
FROM calendar
LEFT JOIN daily_active_users ON daily_active_users.day = calendar.day
GROUP BY release_period
ORDER BY MIN(calendar.day);

-- PART 2: Number of actual status transitions per card.
-- Exclude initial card creation (oldStatus IS NULL) and priority-only changes.
SELECT c.id AS card_id,
       c.name AS card_name,
       COUNT(*) AS status_change_count
FROM card_change_history AS h
JOIN card AS c ON c.id = h.cardID
WHERE h.oldStatus IS NOT NULL
  AND h.oldStatus <> h.newStatus
GROUP BY c.id, c.name
ORDER BY status_change_count DESC, c.name ASC;

"""

if __name__ == "__main__":
    print(SQL_QUERIES)
