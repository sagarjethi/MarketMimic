# HTN 2025 Trading Simulator - Setup Guide

## ✅ Current Status
- ✅ Python virtual environment created and activated
- ✅ Backend dependencies installed (Cerebras SDK, Boto3, etc.)
- ✅ Frontend dependencies installed (React, Vite, etc.)
- ✅ Backend components tested and working
- ✅ Frontend development server running on http://localhost:5173

## 🚀 How to Run the Project

### 1. Frontend (Already Running)
The React frontend is currently running on **http://localhost:5173**

You can access it in your browser at: http://localhost:5173

### 2. Backend Setup
To run the backend market simulator:

```bash
# Navigate to project root
cd /Users/sagarjethi/project/product/htn-2025

# Activate virtual environment
source venv/bin/activate

# Run the backend
cd exchange
python main.py
```

## 🔧 Environment Variables Needed

### For Full Functionality (Optional)
To enable all features, you'll need to set up these environment variables:

#### Backend (.env file in exchange/ directory):
```
CEREBRAS_API_KEY=your_cerebras_api_key_here
```

#### Frontend (.env file in tradeOff/ directory):
```
VITE_AWS_ACCESS_KEY_ID=your_aws_access_key_here
VITE_AWS_SECRET_ACCESS_KEY=your_aws_secret_key_here
VITE_RBC_API_TOKEN=your_rbc_api_token_here
VITE_JWT_SECRET=your_jwt_secret_here
```

## 🎮 How to Use

### Without AWS Setup (Demo Mode)
1. Open http://localhost:5173 in your browser
2. The app will run in demo mode with mock data
3. You can still experience the trading interface and onboarding

### With Full Setup
1. Set up the environment variables above
2. Run the backend: `python exchange/main.py`
3. The frontend will connect to live market data from DynamoDB

## 🧪 Testing Components

### Test Backend Components:
```bash
source venv/bin/activate
python -c "
from exchange.classes.OrderBook import OrderBook
order_book = OrderBook()
order_book.add_order('buy', 100.0)
order_book.add_order('sell', 99.0)
print('Candle:', order_book.get_candle())
"
```

### Test Frontend:
- Visit http://localhost:5173
- Complete the onboarding flow
- Try the trading interface

## 📁 Project Structure
```
htn-2025/
├── exchange/           # Python backend
│   ├── classes/        # Core simulation classes
│   ├── database/       # Database utilities
│   └── main.py         # Main entry point
├── tradeOff/           # React frontend
│   ├── src/            # Source code
│   ├── public/         # Static assets
│   └── package.json    # Dependencies
└── venv/               # Python virtual environment
```

## 🎯 Features Available
- ✅ Real-time market simulation
- ✅ Interactive trading interface
- ✅ Financial charts and visualization
- ✅ News feed integration
- ✅ Position management
- ✅ Onboarding tutorial
- ✅ Responsive design

## 🔍 Troubleshooting

### Backend Issues:
- Make sure virtual environment is activated: `source venv/bin/activate`
- Check Python version: `python --version` (should be 3.13+)

### Frontend Issues:
- Check Node version: `node --version` (should be 18+)
- Reinstall dependencies: `cd tradeOff && npm install`
- Clear cache: `npm run dev -- --force`

### Port Conflicts:
- Frontend runs on port 5173 by default
- Backend doesn't use a port (it's a data generator)

## 🎉 You're Ready!
The project is now set up and running! Visit http://localhost:5173 to start trading.
