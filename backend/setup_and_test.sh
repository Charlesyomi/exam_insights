#!/bin/bash

# ExamSense Backend - Complete Setup and Test Script
# Run this to set up everything and test the backend

echo "================================================================"
echo "  EXAMSENSE BACKEND - AUTOMATED SETUP & TEST"
echo "================================================================"
echo ""

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Step 1: Check Python
echo "Step 1: Checking Python installation..."
if command -v python3 &> /dev/null; then
    PYTHON_CMD=python3
elif command -v python &> /dev/null; then
    PYTHON_CMD=python
else
    echo -e "${RED}❌ Python not found. Please install Python 3.8+${NC}"
    exit 1
fi

PYTHON_VERSION=$($PYTHON_CMD --version 2>&1 | awk '{print $2}')
echo -e "${GREEN}✅ Found Python $PYTHON_VERSION${NC}"
echo ""

# Step 2: Install dependencies
echo "Step 2: Installing Python dependencies..."
$PYTHON_CMD -m pip install -q --upgrade pip
$PYTHON_CMD -m pip install -q -r requirements.txt

if [ $? -eq 0 ]; then
    echo -e "${GREEN}✅ Dependencies installed${NC}"
else
    echo -e "${RED}❌ Failed to install dependencies${NC}"
    exit 1
fi
echo ""

# Step 3: Generate mock PDFs
echo "Step 3: Generating mock PDF files..."
echo ""

echo "  Generating lecture slides..."
$PYTHON_CMD generate_mock_slides.py
if [ $? -ne 0 ]; then
    echo -e "${RED}❌ Failed to generate slides${NC}"
    exit 1
fi

echo ""
echo "  Generating exam papers..."
$PYTHON_CMD generate_mock_exams.py
if [ $? -ne 0 ]; then
    echo -e "${RED}❌ Failed to generate exams${NC}"
    exit 1
fi

echo ""
echo -e "${GREEN}✅ Mock PDFs generated successfully${NC}"
echo ""

# Step 4: Check if test_data directory has files
if [ -d "test_data" ] && [ "$(ls -A test_data)" ]; then
    FILE_COUNT=$(ls -1 test_data/*.pdf 2>/dev/null | wc -l)
    echo -e "${GREEN}✅ Found $FILE_COUNT PDF files in test_data/${NC}"
else
    echo -e "${RED}❌ test_data directory is empty${NC}"
    exit 1
fi
echo ""

# Step 5: Start Flask server in background
echo "Step 5: Starting Flask backend server..."
$PYTHON_CMD app.py &
SERVER_PID=$!

# Wait for server to start
echo "  Waiting for server to start..."
sleep 5

# Check if server is running
if kill -0 $SERVER_PID 2>/dev/null; then
    echo -e "${GREEN}✅ Server started (PID: $SERVER_PID)${NC}"
else
    echo -e "${RED}❌ Server failed to start${NC}"
    exit 1
fi
echo ""

# Step 6: Run tests
echo "Step 6: Running automated tests..."
echo ""
sleep 2

$PYTHON_CMD test_backend.py

TEST_EXIT_CODE=$?

# Step 7: Cleanup
echo ""
echo "Step 7: Cleaning up..."
echo "  Stopping Flask server (PID: $SERVER_PID)..."
kill $SERVER_PID 2>/dev/null

sleep 2

# Final summary
echo ""
echo "================================================================"
if [ $TEST_EXIT_CODE -eq 0 ]; then
    echo -e "${GREEN}  ✅ ALL TESTS PASSED!${NC}"
    echo "================================================================"
    echo ""
    echo "Your backend is fully functional and ready!"
    echo ""
    echo "To start the backend manually:"
    echo "  $PYTHON_CMD app.py"
    echo ""
    echo "Then access it at: http://localhost:5000"
else
    echo -e "${YELLOW}  ⚠️  Some tests may have failed${NC}"
    echo "================================================================"
    echo ""
    echo "Check the test output above for details."
    echo "You can still start the backend manually:"
    echo "  $PYTHON_CMD app.py"
fi
echo ""