# Homecare Heroes — Material Take-Offs (Rev 1 MVP)

Browser-based MVP built with FastAPI + React. Ready for Render + Supabase.

## One-Click Deploy (Render Blueprint)
1. Create a free account at Render.com
2. New Blueprint > Upload `render.yaml`
3. Render will provision:
   - **hch-takeoff-api** (FastAPI backend)
   - **hch-takeoff-frontend** (React/Vite build served statically)
   - **hch-takeoff-db** (Postgres)
4. Once deployed, set `VITE_API_URL` in the frontend service to the backend URL if needed.

## Supabase (Optional)
If you prefer Supabase, run `supabase_schema.sql` in your SQL editor to create tables.

## Local Dev (optional)
```bash
# backend
pip install -r backend/requirements.txt
uvicorn backend.main:app --reload

# frontend
cd frontend && npm i && npm run dev
```

## Initial Admin
POST /auth/signup
```json
{"name":"Terrell Boyes","email":"terrellb@yourhomecareheroes.com","password":"TempPass123!","role":"admin"}
```

## Trades (preload suggestion)
Framing, Roofing, Siding, Sheathing, Doors & Windows, Paint, Flooring, Insulation

## Future-Proofing Hooks
- Stable REST endpoints for projects, files, takeoffs
- Export services are modular to add "push to JobTread" later
- Add an `/integrations/jobtread` route to map takeoff items to JobTread cost codes
- Versioned API `2025-08-08` for change control
