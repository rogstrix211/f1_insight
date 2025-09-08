# F1 Insight

**Advanced Formula One Data Science and Analytics Platform**

## Structure

- `frontend/` – Next.js (React, TypeScript, Tailwind)
- `backend/` – FastAPI (Python), RESTful API, ML integration ready
- `data_science/` – Jupyter/ML pipeline bootstrap
- `database/` – SQL scripts, migrations

## Getting Started

1. **Clone the repo or download all files**
2. **Copy `.env.template` to `.env` and set up variables**
3. **Run with Docker Compose:**
   ```bash
   docker-compose up --build
   ```

4. **Visit:**
   - Frontend: [http://localhost:3000](http://localhost:3000)
   - Backend: [http://localhost:8000/docs](http://localhost:8000/docs) (Swagger UI)

## Next Steps

- Build advanced UI dashboards in `frontend/`
- Expand API and ML logic in `backend/`
- Develop predictive models in `data_science/`