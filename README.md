# Supply Chain Control Tower

A supply chain management platform with a React dashboard and a set of microservices for simulation, optimization, authentication and partner collaboration.

## Features

- **Control Tower**: one view of inventory, logistics, suppliers, risks and partner exceptions
- **Digital Twin**: discrete-event simulation (SimPy) of inventory under scenarios such as demand spikes, supplier failure and port congestion
- **Optimization**: safety stock, reorder point and EOQ recommendations, plus vehicle routing with Google OR-Tools
- **Marine visibility**: vessel tracking and supply map (Leaflet)
- **Network graph**: D3 visualization of the supplier → plant → warehouse → customer network
- **Collaboration**: partner list and a shared exception inbox with comments

## Architecture

```
React (Vite) ──► API Gateway :3000 ──┬─► auth-service          :3001  (Node, JWT)
                                     ├─► digital-twin-service  :3002  (FastAPI + SimPy)
                                     ├─► optimization-service  :3003  (FastAPI + OR-Tools)
                                     └─► collaboration-service :3004  (Node)
```

Gateway routes: `/api/auth/*`, `/api/digital-twin/*`, `/api/optimization/*`, `/api/collaboration/*`.

## Getting started

### Frontend only

```bash
npm install
npm run dev
```

Open http://localhost:5173. Sign-in is mocked in the browser, so any email works. The Digital Twin page calls the simulation service and shows clearly labelled demo data if the service isn't running.

### Full stack with Docker

```bash
docker compose up --build
npm run dev
```

### Configuration

| Variable | Where | Default |
|---|---|---|
| `VITE_DIGITAL_TWIN_URL` | frontend (`.env`) | `http://localhost:3002` |
| `JWT_SECRET` | auth-service | dev-only fallback; set a real secret outside local dev |

## Tests

```bash
cd backend/optimization-service
pip install -r requirements.txt pytest
pytest
```

## Tech stack

React 18, Vite, React Router, D3, Leaflet · Node.js / Express · Python, FastAPI, SimPy, OR-Tools · Docker Compose · Netlify / Vercel for the frontend
