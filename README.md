# CarCheck PK Backend (Phase 1)

Run locally:
1. `npm install`
2. copy `.env.example` to `.env`, fill MONGODB_URI and JWT_SECRET
3. `npm run dev`  -> http://localhost:4000/api/v1/health

Endpoints so far:
- GET  /                      server alive
- GET  /api/v1/health         server + MongoDB alive
- POST /api/v1/auth/register  {email, password, name?}
- POST /api/v1/auth/login     {email, password}
- GET  /api/v1/auth/me        (Bearer token)
