#!/bin/bash
# Quick deployment script for StressPredictor

echo "🚀 StressPredictor Heroku Deployment Helper"
echo "============================================"
echo ""

# Check if heroku cli is installed
if ! command -v heroku &> /dev/null; then
    echo "❌ Heroku CLI is not installed."
    echo "Please install it from: https://devcenter.heroku.com/articles/heroku-cli"
    exit 1
fi

echo "✓ Heroku CLI found"

# Check if git is installed
if ! command -v git &> /dev/null; then
    echo "❌ Git is not installed."
    exit 1
fi

echo "✓ Git found"
echo ""

# Display next steps
echo "📋 Next Steps:"
echo "============================================"
echo ""
echo "1. Create a Heroku app:"
echo "   $ heroku create your-app-name"
echo ""
echo "2. Set environment variables:"
echo "   $ heroku config:set SECRET_KEY='your-secret-key'"
echo "   $ heroku config:set DEBUG='False'"
echo "   $ heroku config:set ALLOWED_HOSTS='your-app-name.herokuapp.com'"
echo ""
echo "3. Add PostgreSQL database:"
echo "   $ heroku addons:create heroku-postgresql:hobby-dev"
echo ""
echo "4. Add Heroku remote:"
echo "   $ heroku git:remote -a your-app-name"
echo ""
echo "5. Deploy:"
echo "   $ git push heroku main"
echo ""
echo "6. Run migrations:"
echo "   $ heroku run python manage.py migrate"
echo ""
echo "7. Train ML model (optional):"
echo "   $ heroku run python train_xgboost_model.py"
echo ""
echo "8. View logs:"
echo "   $ heroku logs -t"
echo ""
echo "📖 For detailed instructions, see HEROKU_DEPLOYMENT.md"
