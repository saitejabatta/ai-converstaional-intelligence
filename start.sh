#!/bin/bash

echo "🚀 Starting Backend..."

uvicorn backend.app.main:app --reload --port 8001 &

BACKEND_PID=$!

echo "🎨 Starting Frontend..."

cd frontend && npm run dev

kill $BACKEND_PID