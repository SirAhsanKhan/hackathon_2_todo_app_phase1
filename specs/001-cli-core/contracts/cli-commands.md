# CLI Contracts: Core CLI

**Feature**: Core CLI (`001-cli-core`)

## Command Structure

Entry point: `todo` (or `python -m todo`)

### 1. Add Task
- **Command**: `add <title>`
- **Options**: 
  - `--description`, `-d`: (String) Optional description.
- **Output**: 
  - Success: "✅ Task added: [ID] [Title]"
  - Error: "❌ Error: Title cannot be empty"

### 2. List Tasks
- **Command**: `list`
- **Options**:
  - `--status`, `-s`: (String) Filter by "Pending" or "Done".
- **Output**:
  - Table with columns: ID, Title, Status, Created.
  - Colors: Pending=Yellow, Done=Green.

### 3. Complete Task
- **Command**: `complete <id>`
- **Output**:
  - Success: "✅ Task [ID] marked as Done."
  - Error: "❌ Task [ID] not found."

### 4. Delete Task
- **Command**: `delete <id>`
- **Output**:
  - Success: "🗑️ Task [ID] deleted."
  - Error: "❌ Task [ID] not found."

### 5. Update Task
- **Command**: `update <id>`
- **Options**:
  - `--title`, `-t`: (String) New title.
  - `--description`, `-d`: (String) New description.
- **Output**:
  - Success: "✏️ Task [ID] updated."
  - Error: "❌ Task [ID] not found."

### 6. View Task
- **Command**: `view <id>`
- **Output**:
  - Panel showing full details: Title, ID, Status, Description, Timestamps.
