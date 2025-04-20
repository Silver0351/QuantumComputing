#!/bin/bash
# Script to clean the project for deployment

echo "Cleaning project for deployment..."

# Remove simulation results and test data
echo "Removing simulation and test results..."
rm -rf *_results/
rm -rf */simulation_results/
rm -rf */test_results/
rm -rf */validation_results/
rm -rf */visualization_results/
rm -rf */logic_test_results/
rm -rf */dr9_test_results/
rm -rf */tesla_router_test_results/
rm -rf */benchmark_results/
rm -rf */quantum_states/

# Remove large binary files
echo "Removing large binary files..."
find . -name "*.bin" -type f -delete
find . -name "*.model" -type f -delete
find . -name "*.tar" -type f -delete
find . -name "*.zip" -type f -delete
find . -name "*.h5" -type f -delete
find . -name "*.pkl" -type f -delete
find . -name "*.npy" -type f -delete
find . -name "*.npz" -type f -delete
find . -name "*.pt" -type f -delete
find . -name "*.pth" -type f -delete

# Clear cache directories
echo "Clearing cache directories..."
rm -rf .cache/
rm -rf __pycache__/
find . -name "__pycache__" -type d -exec rm -rf {} +

# Update main.py to use simplified components
echo "Updating main.py to use simplified components..."
if [ -f main.py.new ]; then
  mv main.py main.py.original
  mv main.py.new main.py
  echo "main.py updated to simplified version."
else
  echo "main.py.new not found. No changes made to main.py."
fi

# Create .gitignore if it doesn't exist
if [ ! -f .gitignore ]; then
  echo "Creating .gitignore..."
  cat > .gitignore << 'EOL'
# Python virtual environments
__pycache__/
*.py[cod]
*$py.class
*.so
.Python
build/
develop-eggs/
dist/
downloads/
eggs/
.eggs/
lib/
lib64/
parts/
sdist/
var/
wheels/
*.egg-info/
.installed.cfg
*.egg

# Virtual environment
venv/
ENV/
env/

# Distribution / packaging
.Python
env/
build/
develop-eggs/
dist/
downloads/
eggs/
.eggs/
lib/
lib64/
parts/
sdist/
var/
*.egg-info/
.installed.cfg
*.egg

# Large data and cache files
*.bin
*.model
*.gz
*.tar
*.zip
*.pkl
*.h5
*.npy
*.npz
*.pth
*.pt
*.onnx

# Simulation results (can be regenerated)
*_results/
*/simulation_results/
*/test_results/
*/validation_results/
*/visualization_results/
*/logic_test_results/
*/dr9_test_results/
*/tesla_router_test_results/
*/benchmark_results/
*/quantum_states/

# Large log files
*.log

# OS specific files
.DS_Store
.DS_Store?
._*
.Spotlight-V100
.Trashes
ehthumbs.db
Thumbs.db
EOL
fi

# Check size after cleaning
echo "Checking directory sizes after cleaning..."
du -h -d 1 .

echo "Project cleaning complete!"
echo "Note: You may still need to remove other large files or directories as needed."
echo "Check the DEPLOYMENT_GUIDE.md for more information."