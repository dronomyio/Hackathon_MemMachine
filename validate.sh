#!/bin/bash

# Validation script for MemMachine Amnesia Test

echo "========================================"
echo "MemMachine Amnesia Test - Validation"
echo "========================================"
echo ""

# Check Python files
echo "Checking Python syntax..."
cd benchmark
python3 -m py_compile amnesia_test.py agents/*.py utils/*.py 2>&1
if [ $? -eq 0 ]; then
    echo "✓ All Python files have valid syntax"
else
    echo "✗ Python syntax errors found"
    exit 1
fi
cd ..
echo ""

# Check required files
echo "Checking required files..."
REQUIRED_FILES=(
    "docker-compose.yml"
    ".env.example"
    "README.md"
    "benchmark/Dockerfile"
    "benchmark/requirements.txt"
    "benchmark/amnesia_test.py"
    "benchmark/agents/__init__.py"
    "benchmark/agents/base_agent.py"
    "benchmark/agents/basic_agent.py"
    "benchmark/agents/memmachine_agent.py"
    "benchmark/utils/__init__.py"
    "benchmark/utils/llm_client.py"
    "benchmark/utils/test_runner.py"
    "memmachine/configuration.yml"
)

ALL_PRESENT=true
for file in "${REQUIRED_FILES[@]}"; do
    if [ -f "$file" ]; then
        echo "  ✓ $file"
    else
        echo "  ✗ $file (missing)"
        ALL_PRESENT=false
    fi
done

if [ "$ALL_PRESENT" = true ]; then
    echo "✓ All required files present"
else
    echo "✗ Some files are missing"
    exit 1
fi
echo ""

# Check YAML syntax
echo "Checking YAML files..."
python3 -c "import yaml; yaml.safe_load(open('docker-compose.yml'))" 2>&1
if [ $? -eq 0 ]; then
    echo "✓ docker-compose.yml is valid YAML"
else
    echo "✗ docker-compose.yml has YAML errors"
    exit 1
fi

python3 -c "import yaml; yaml.safe_load(open('memmachine/configuration.yml'))" 2>&1
if [ $? -eq 0 ]; then
    echo "✓ configuration.yml is valid YAML"
else
    echo "✗ configuration.yml has YAML errors"
    exit 1
fi
echo ""

echo "========================================"
echo "✓ All validation checks passed!"
echo "========================================"
echo ""
echo "Next steps:"
echo "1. Copy .env.example to .env"
echo "2. Add your API key to .env"
echo "3. Run: docker compose up"
echo ""
