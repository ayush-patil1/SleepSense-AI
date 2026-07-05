# SleepSense AI Architecture Analysis

## 1. Backend Architecture (`/backend`)

The backend is built with **FastAPI**, a high-performance Python web framework, designed to serve a complex machine learning pipeline and handle user data.

### Key Technologies & Libraries
- **Framework:** FastAPI, Uvicorn
- **Database:** SQLite (via `SQLAlchemy` ORM)
- **Authentication:** JWT (JSON Web Tokens) with `passlib` and `pyjwt`
- **Machine Learning & Data Processing:** `torch`, `xgboost`, `tensorflow`, `transformers`, `pandas`, `numpy`, `librosa`, `joblib`

### Project Structure (`/backend/app`)
- `main.py`: The entry point containing API routes, dependency injections, and app initialization.
- `api.py`: Contains the core "Triple-Fusion Engine" logic. It loads models and features three distinct ML pipelines:
  - **Physical:** Uses an **XGBoost Classifier** (`sleep_model_v3.json`) analyzing biometric and demographic data.
  - **Mental:** Utilizes **MentalBERT** via HuggingFace `transformers` for sequence classification based on text input.
  - **Vocal:** Uses a **1D-CNN TensorFlow/Keras** model (`voice_model.h5`) evaluating MFCC features extracted from audio via `librosa`.
- `models.py` & `schemas.py`: Define SQLAlchemy ORM database models and Pydantic schemas for data validation and API payloads.
- `database.py`: Manages the SQLite database connection (`sleepsense.db`).
- `auth.py`: Handles password hashing, verification, and JWT generation for secure access.

---

## 2. Frontend Architecture (`/sleepsense-ui`)

The frontend is a modern Single Page Application (SPA) built to provide a responsive and interactive user interface.

### Key Technologies & Libraries
- **Core Library:** React (v19)
- **Build Tool:** Vite
- **Routing:** React Router (`react-router-dom`)
- **Styling:** Tailwind CSS (`tailwindcss`, `postcss`) integrated with class merging utilities (`clsx`, `tailwind-merge`).
- **Icons:** Lucide React (`lucide-react`)

### Project Structure (`/sleepsense-ui/src`)
- `components/`: Contains reusable React components.
- `pages/`: Likely maps to different route views (e.g., Dashboard, Login, Reports).
- `contexts/` & `hooks/`: Used for state management and reusable logic across the application.
- `utils/`: Helper functions and utilities.
- `App.jsx` & `main.jsx`: Root components handling the React tree rendering and routing setup.
- `index.css` & `App.css`: Global and component-specific styling logic, supplementing Tailwind.

## Summary

**SleepSense AI** is a full-stack web application employing a client-server model. The **React/Vite frontend** handles the presentation layer and state management, providing a modern interface styled with Tailwind CSS. It communicates with the **FastAPI backend** which acts as the core processing hub. The backend securely manages user data in an SQLite database and orchestrates a sophisticated "Triple-Fusion" machine learning engine—combining XGBoost, BERT, and CNN models—to provide comprehensive physical, mental, and vocal health assessments.
