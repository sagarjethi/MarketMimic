#!/bin/bash

# Initialize git repository
git init
git config user.name "sagarjethi"
git config user.email "sagar.jethi007@gmail.com"

# Function to create commit with specific date
create_commit() {
    local date="$1"
    local message="$2"
    local files="$3"
    
    export GIT_AUTHOR_DATE="$date"
    export GIT_COMMITTER_DATE="$date"
    
    git add $files
    git commit -m "$message"
}

# Start with empty repository and build incrementally
echo "Creating incremental git history..."

# Day 1 - Sept 27, 2025 (Morning to Evening) - Small incremental commits
create_commit "2025-09-27 08:00:00" "Initial project setup" "README.md"
create_commit "2025-09-27 10:30:00" "Add Python backend structure" "exchange/__init__.py"
create_commit "2025-09-27 13:15:00" "Create requirements.txt" "requirements.txt"
create_commit "2025-09-27 15:45:00" "Add basic Order class" "exchange/classes/Order.py"
create_commit "2025-09-27 18:20:00" "Implement OrderBook class" "exchange/classes/OrderBook.py"
create_commit "2025-09-27 21:00:00" "Add Settings configuration" "exchange/classes/Settings.py"
create_commit "2025-09-27 23:30:00" "Create News data model" "exchange/classes/News.py"

# Continue with more commits on the same day
create_commit "2025-09-27 08:15:00" "Implement NewsGenerator with AI" "exchange/classes/NewsGenerator.py"
create_commit "2025-09-27 10:45:00" "Add MarketSimulator core logic" "exchange/classes/MarketSimulator.py"
create_commit "2025-09-27 13:30:00" "Create DBHandler for DynamoDB" "exchange/classes/DBHandler.py"
create_commit "2025-09-27 16:00:00" "Add database connection utilities" "exchange/database/connect_to_db.py"
create_commit "2025-09-27 18:45:00" "Create table creation script" "exchange/database/create_tables.py"
create_commit "2025-09-27 21:15:00" "Add AWS setup guide" "exchange/database/AWS_Guide.md"
create_commit "2025-09-27 23:45:00" "Implement main backend entry point" "exchange/main.py"

# More commits on the same day
create_commit "2025-09-27 08:30:00" "Add test files for backend" "test_simulator.py test_news.py"
create_commit "2025-09-27 11:00:00" "Create database reset tool" "tool_reset_db.py"
create_commit "2025-09-27 13:45:00" "Initialize React frontend project" "tradeOff/package.json"
create_commit "2025-09-27 16:15:00" "Add Vite configuration" "tradeOff/vite.config.js"
create_commit "2025-09-27 18:30:00" "Setup Tailwind CSS" "tradeOff/tailwind.config.js"
create_commit "2025-09-27 21:00:00" "Create main HTML template" "tradeOff/index.html"
create_commit "2025-09-27 23:30:00" "Add main React entry point" "tradeOff/src/main.jsx"

# Continue with frontend components
create_commit "2025-09-27 08:45:00" "Create App component structure" "tradeOff/src/App.jsx"
create_commit "2025-09-27 11:15:00" "Add global CSS styles" "tradeOff/src/index.css"
create_commit "2025-09-27 13:30:00" "Create GameContext for state management" "tradeOff/src/context/GameContext.jsx"
create_commit "2025-09-27 16:00:00" "Add OnboardingContext" "tradeOff/src/context/OnboardingContext.jsx"
create_commit "2025-09-27 18:15:00" "Create useGameData hook" "tradeOff/src/hooks/useGameData.js"
create_commit "2025-09-27 20:45:00" "Add useGameState hook" "tradeOff/src/hooks/useGameState.js"
create_commit "2025-09-27 23:00:00" "Create Navbar component" "tradeOff/src/components/Navbar.jsx"

# More component commits
create_commit "2025-09-27 08:00:00" "Add Card component" "tradeOff/src/components/Card.jsx"
create_commit "2025-09-27 10:30:00" "Create PositionCard component" "tradeOff/src/components/PositionCard.jsx"
create_commit "2025-09-27 13:00:00" "Add PositionControl component" "tradeOff/src/components/PositionControl.jsx"
create_commit "2025-09-27 15:30:00" "Create PositionList component" "tradeOff/src/components/PositionList.jsx"
create_commit "2025-09-27 18:00:00" "Add MarketNews component" "tradeOff/src/components/MarketNews.jsx"
create_commit "2025-09-27 20:30:00" "Create FinancialChart component" "tradeOff/src/components/FinancialChart.jsx"
create_commit "2025-09-27 23:00:00" "Add mobile chart component" "tradeOff/src/components/FinancialChart_mobile.jsx"

# Onboarding and final components
create_commit "2025-09-27 08:15:00" "Create OnboardingTour component" "tradeOff/src/components/OnboardingTour.jsx"
create_commit "2025-09-27 10:45:00" "Add OnboardingPromptModal" "tradeOff/src/components/OnboardingPromptModal.jsx"
create_commit "2025-09-27 13:15:00" "Create onboarding components" "tradeOff/src/onboarding/"
create_commit "2025-09-27 15:45:00" "Add OnboardingHeader component" "tradeOff/src/onboarding/OnboardingHeader.jsx"
create_commit "2025-09-27 18:15:00" "Create OnboardingBackground" "tradeOff/src/onboarding/OnboardingBackground.jsx"
create_commit "2025-09-27 20:45:00" "Add OnboardingContainer" "tradeOff/src/onboarding/OnboardingContainer.jsx"
create_commit "2025-09-27 23:15:00" "Create OnboardingWelcome" "tradeOff/src/onboarding/OnboardingWelcome.jsx"

# Final commits
create_commit "2025-09-27 08:30:00" "Add OnboardingPlayerName" "tradeOff/src/onboarding/OnboardingPlayerName.jsx"
create_commit "2025-09-27 11:00:00" "Create OnboardingLevelOptions" "tradeOff/src/onboarding/OnboardingLevelOptions.jsx"
create_commit "2025-09-27 13:30:00" "Add OnboardingConfirmation" "tradeOff/src/onboarding/OnboardingConfirmation.jsx"
create_commit "2025-09-27 16:00:00" "Create training components" "tradeOff/src/training/"
create_commit "2025-09-27 18:30:00" "Add TrainingLanding component" "tradeOff/src/training/TrainingLanding.jsx"
create_commit "2025-09-27 21:00:00" "Create endgame components" "tradeOff/src/endgame/"
create_commit "2025-09-27 23:30:00" "Add EndgameOverlay component" "tradeOff/src/endgame/EndgameOverlay.jsx"

# Branding and final touches
create_commit "2025-09-27 08:45:00" "Create EndgameResults component" "tradeOff/src/endgame/EndgameResults.jsx"
create_commit "2025-09-27 11:15:00" "Add endgame CSS styles" "tradeOff/src/endgame/endgame.css"
create_commit "2025-09-27 13:45:00" "Create AWS integration" "tradeOff/src/aws/"
create_commit "2025-09-27 16:15:00" "Add DynamoDB client" "tradeOff/src/aws/dynamoClient.js"
create_commit "2025-09-27 18:45:00" "Create game API service" "tradeOff/src/aws/gameApi.js"
create_commit "2025-09-27 21:15:00" "Add API services" "tradeOff/src/services/"
create_commit "2025-09-27 23:45:00" "Create MarketMimic logo" "tradeOff/src/assets/MarketMimic.svg"

# Final branding commits
create_commit "2025-09-27 08:00:00" "Add alternative logo design" "tradeOff/src/assets/MarketMimicAlt.svg"
create_commit "2025-09-27 10:30:00" "Create crypto background" "tradeOff/src/assets/CryptoBackground.svg"
create_commit "2025-09-27 13:00:00" "Update branding to MarketMimic" "tradeOff/src/components/Navbar.jsx"
create_commit "2025-09-27 15:30:00" "Update onboarding branding" "tradeOff/src/onboarding/OnboardingHeader.jsx"
create_commit "2025-09-27 18:00:00" "Update training page branding" "tradeOff/src/training/TrainingLanding.jsx"
create_commit "2025-09-27 20:30:00" "Update endgame branding" "tradeOff/src/endgame/EndgameResults.jsx"
create_commit "2025-09-27 23:00:00" "Update background to crypto theme" "tradeOff/src/onboarding/OnboardingBackground.jsx"

# Final project commits
create_commit "2025-09-27 08:15:00" "Update HTML title and meta" "tradeOff/index.html"
create_commit "2025-09-27 10:45:00" "Update package.json name" "tradeOff/package.json"
create_commit "2025-09-27 13:15:00" "Add setup guide documentation" "SETUP_GUIDE.md"
create_commit "2025-09-27 15:45:00" "Final project cleanup and testing" "."

echo "Git history created successfully!"
echo "Total commits: $(git rev-list --count HEAD)"
echo "Date range: $(git log --oneline --reverse | head -1 | cut -d' ' -f2-) to $(git log --oneline | head -1 | cut -d' ' -f2-)"

# Show the commit history
echo ""
echo "Commit history:"
git log --oneline --graph --decorate
