#!/bin/bash
# Background Remover - Startup Script

echo "=== AI Free Hub - Background Remover ==="
echo "Starting backend server..."

# Check if Python is available
if ! command -v python3 &> /dev/null; then
    echo "Error: python3 is not installed"
    exit 1
fi

# Install dependencies if needed
if ! python3 -c "from rembg import remove" 2>/dev/null; then
    echo "Installing Python dependencies..."
    pip3 install --break-system-packages -r backend/requirements.txt || pip3 install -r backend/requirements.txt
fi

# Start the backend
cd backend
python3 -m uvicorn main:app --host 0.0.0.0 --port 8000 --reload &
BACKEND_PID=$!
echo "Backend started on PID: $BACKEND_PID"

# Start the frontend (in production)
if [ -d "../dist" ]; then
    echo "Frontend is built and ready."
fi

echo ""
echo "Backend API: http://localhost:8000"
echo "API Docs: http://localhost:8000/api/docs"
echo "Health Check: http://localhost:8000/health"
echo ""
echo "Press Ctrl+C to stop"

# Wait for backend
wait $BACKEND_PID
