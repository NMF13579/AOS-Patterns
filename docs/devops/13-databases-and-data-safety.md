# Databases and Data Safety

Databases store the data that the application uses.

## What the agent should know

- which database is used;
- whether the data is production or test;
- whether schema changes are involved;
- whether backups exist;
- whether the restore path is tested;
- whether a migration can be rolled back.

## Common database risks

- data loss
- corrupted rows
- schema mismatch
- long-running migration
- lock contention
- wrong database target

## Safe database advice

Before changing data or schema, the agent should help verify:
- target database;
- time window;
- backup status;
- rollback plan;
- monitoring during the change.

## Plain-language explanation

For a non-programmer:
> "The database is the filing cabinet of the app. We need to be very careful before changing it, because that is where important information lives."

## Good recovery questions

- What data is missing?
- When was it last known good?
- Is there a backup from before the problem?
- Was the change caused by a release or import?
