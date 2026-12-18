# # Step 1: Create project folder
# New-Item -ItemType Directory -Name "food-delivery-pipeline" -Force
# cd food-delivery-pipeline

# # Step 2: Initialize Git
# git init

# # Step 3: Create folders
# New-Item -ItemType Directory -Force -Path "src"
# New-Item -ItemType Directory -Force -Path "data/raw"
# New-Item -ItemType Directory -Force -Path "data/processed"
# New-Item -ItemType Directory -Force -Path "docs"
# New-Item -ItemType Directory -Force -Path "tests"

# # Step 4: Create .gitkeep files
# New-Item -ItemType File -Force -Path "src/.gitkeep"
# New-Item -ItemType File -Force -Path "data/raw/.gitkeep"
# New-Item -ItemType File -Force -Path "data/processed/.gitkeep"
# New-Item -ItemType File -Force -Path "docs/.gitkeep"
# New-Item -ItemType File -Force -Path "tests/.gitkeep"

# # Step 5: Create .gitignore
# @"
# venv/
# .env
# __pycache__/
# *.pyc
# *.log
# config.ini
# secrets.json
# "@ | Set-Content ".gitignore"

# # Step 6: First commit
# git add .
# git commit -m "feat: initialise project structure"

# # Step 7: Create README.md
# @"
# # Food Delivery Demand Analytics

# ## Problem Statement

# Food delivery companies receive many orders every day. Analysing order data helps understand customer demand, delivery trends, popular food items and business performance. This project aims to analyse food delivery data and generate useful business insights.

# ## Folder Structure

# | Folder | Purpose |
# |---|---|
# | src/ | Python source code |
# | data/raw/ | Original datasets |
# | data/processed/ | Cleaned datasets |
# | docs/ | Project documentation |
# | tests/ | Testing files |

# ## Setup Instructions

# 1. Clone the repository.
# 2. Open the project folder.
# 3. Install required Python libraries.
# 4. Run Python scripts from the src folder.

# ## Usage

# Project usage instructions will be added here.
# "@ | Set-Content "README.md"

# # Step 8: Second commit
# git add README.md .gitignore
# git commit -m "docs: add README and .gitignore"

# # Step 9: Create test files
# New-Item -ItemType File -Force -Path "notes.log"
# New-Item -ItemType File -Force -Path "data/raw/orders_sample.txt"

# # Step 10: Check Git status
# git status

# # Step 11: Check ignored files
# git status --ignored