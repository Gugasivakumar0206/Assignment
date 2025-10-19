# TaskBoard API (FastAPI + Punq + MongoDB + Motor)

Clean-architecture style FastAPI REST API with DI (Punq), async Motor driver, and relationship collections.

## Tech
- FastAPI
- Punq (dependency injection)
- Motor (async MongoDB)
- Pydantic v2
- Python 3.10+

## Project Layout
```
app/
  controllers/           # FastAPI route adapters
  entities/              # Domain objects (dataclasses)
  repositories/          # MongoDB access (Motor)
  schemas/               # Pydantic request/response models
  use_cases/             # Business logic
  container.py           # Punq container + DI helper
  main.py                # FastAPI app factory & background job
run.py                   # uvicorn entry point
requirements.txt
.env.example
```

## Getting Started (VS Code)
1. **Clone / unzip** this folder.
2. **Create & activate venv**
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # Windows: .venv\Scripts\activate
   ```
3. **Install deps**
   ```bash
   pip install -r requirements.txt
   ```
4. **Set environment**
   ```bash
   cp .env.example .env
   # edit .env if needed (MONGO_URI, DB_NAME)
   ```
5. **Run MongoDB** (Docker example)
   ```bash
   docker run -d --name mongo -p 27017:27017 mongo:6
   ```
6. **Start API**
   ```bash
   python run.py
   # Open http://localhost:8000/docs
   ```

## Endpoints (Core)
- **POST /categories** — Create category
- **POST /tags** — Create tag
- **POST /tasks** — Create task (relationships stored in tasks_categories / tasks_tags)
- **GET /tasks** — List tasks (filters: `category_id`, `tag_id`, `q`; cursor pagination via `cursor` query; `limit` 1..100)
- **PATCH /tasks/{task_id}/status** — Update status
- **DELETE /tasks/{task_id}** — Soft delete

### Cursor Pagination
- Results are sorted by `_id` (desc). Use `next_cursor` from response as `cursor` to fetch next page.
- Example:
  ```
  GET /tasks?limit=10
  -> { "items":[...], "next_cursor":"6543210abc..." }
  GET /tasks?limit=10&cursor=6543210abc...
  ```

## Request / Response Examples (HTTPie)
```bash
# Create category and tag
http POST :8000/categories name=Work description="Office tasks"
http POST :8000/tags name=urgent

# Create task with relationships
http POST :8000/tasks title="Prepare report" description="Monthly financial report" due_date="2025-10-20T09:00:00" status=pending   category_ids:='["<category_id_here>"]' tag_ids:='["<tag_id_here>"]'

# List tasks (filter by category)
http GET :8000/tasks category_id==<category_id_here> limit==5

# Search by keyword
http GET :8000/tasks q==report

# Update status
http PATCH :8000/tasks/<task_id>/status status=in_progress

# Soft delete
http DELETE :8000/tasks/<task_id>
```

## Notes
- IDs returned are Mongo **ObjectId** strings.
- Relationships are in separate collections:
  - `tasks_categories` : `{ task_id: ObjectId, category_id: ObjectId }`
  - `tasks_tags` : `{ task_id: ObjectId, tag_id: ObjectId }`
- Background worker (bonus) runs hourly to mark overdue tasks automatically.

## Testing Tips
- Use Swagger UI at `/docs`.
- Add VS Code launch config for debugging (optional).

## License
MIT
