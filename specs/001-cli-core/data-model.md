# Data Model: Core CLI

**Feature**: Core CLI (`001-cli-core`)
**Source of Truth**: `data/tasks.json`

## Entities

### Task

Represents a single item in the todo list.

| Field | Type | Required | Description | Constraints |
|-------|------|----------|-------------|-------------|
| `id` | Integer | Yes | Unique identifier | Auto-incrementing, > 0 |
| `title` | String | Yes | Short summary | Max 100 chars, non-empty |
| `description` | String | No | Detailed notes | Max 1000 chars |
| `status` | String | Yes | Completion state | Enum: "Pending", "Done" |
| `created_at` | String | Yes | Creation timestamp | ISO 8601 (UTC) |
| `updated_at` | String | Yes | Last update timestamp | ISO 8601 (UTC) |

## Storage Schema (JSON)

The `tasks.json` file will contain a list of Task objects.

```json
[
  {
    "id": 1,
    "title": "Buy Milk",
    "description": "2% fat",
    "status": "Pending",
    "created_at": "2026-01-04T10:00:00Z",
    "updated_at": "2026-01-04T10:00:00Z"
  }
]
```

## ID Generation Strategy

- Find max ID in current list + 1.
- If list empty, start at 1.
- Concurrency not handled (single user CLI).
