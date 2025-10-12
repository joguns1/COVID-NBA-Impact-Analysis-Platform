#!/bin/bash

# COVID-NBA Deployment Script
# This script builds and deploys the containerized application

set -e

echo "🏀 COVID-NBA Deployment Script"
echo "================================="

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Function to print colored output
print_status() {
    echo -e "${BLUE}[INFO]${NC} $1"
}

print_success() {
    echo -e "${GREEN}[SUCCESS]${NC} $1"
}

print_warning() {
    echo -e "${YELLOW}[WARNING]${NC} $1"
}

print_error() {
    echo -e "${RED}[ERROR]${NC} $1"
}

# Check if Docker is running
if ! docker info > /dev/null 2>&1; then
    print_error "Docker is not running. Please start Docker and try again."
    exit 1
fi

print_success "Docker is running"

# Parse command line arguments
ENVIRONMENT=${1:-development}
ACTION=${2:-build}

print_status "Environment: $ENVIRONMENT"
print_status "Action: $ACTION"

case $ACTION in
    "build")
        print_status "Building COVID-NBA application..."
        
        if [ "$ENVIRONMENT" = "production" ]; then
            print_status "Building for production..."
            docker-compose -f docker-compose.prod.yml build --no-cache
        else
            print_status "Building for development..."
            docker-compose build --no-cache
        fi
        
        print_success "Build completed successfully!"
        ;;
        
    "deploy")
        print_status "Deploying COVID-NBA application..."
        
        # Stop any existing containers
        print_status "Stopping existing containers..."
        if [ "$ENVIRONMENT" = "production" ]; then
            docker-compose -f docker-compose.prod.yml down 2>/dev/null || true
        else
            docker-compose down 2>/dev/null || true
        fi
        
        # Start the application
        print_status "Starting containers..."
        if [ "$ENVIRONMENT" = "production" ]; then
            docker-compose -f docker-compose.prod.yml up -d
        else
            docker-compose up -d
        fi
        
        # Wait for services to be healthy
        print_status "Waiting for services to be healthy..."
        sleep 30
        
        # Check backend health
        if curl -f http://localhost:5000/health > /dev/null 2>&1; then
            print_success "Backend is healthy"
        else
            print_warning "Backend health check failed"
        fi
        
        # Check frontend health (if not production or if frontend exposed)
        if [ "$ENVIRONMENT" != "production" ] || curl -f http://localhost:80/health > /dev/null 2>&1; then
            print_success "Frontend is healthy"
        else
            print_warning "Frontend health check failed"
        fi
        
        print_success "Deployment completed!"
        print_status "Application is running at:"
        if [ "$ENVIRONMENT" = "production" ]; then
            print_status "  Frontend: http://localhost"
            print_status "  Backend API: http://localhost/api"
        else
            print_status "  Frontend: http://localhost"
            print_status "  Backend API: http://localhost:5000"
        fi
        ;;
        
    "test")
        print_status "Running tests..."
        
        # Backend tests
        print_status "Running backend tests..."
        cd backend
        if python -m pytest tests/ -v; then
            print_success "Backend tests passed"
        else
            print_error "Backend tests failed"
            exit 1
        fi
        cd ..
        
        # Frontend tests
        print_status "Running frontend tests..."
        cd frontend
        if npm test -- --coverage --watchAll=false; then
            print_success "Frontend tests passed"
        else
            print_error "Frontend tests failed"
            exit 1
        fi
        cd ..
        
        print_success "All tests passed!"
        ;;
        
    "logs")
        print_status "Showing application logs..."
        if [ "$ENVIRONMENT" = "production" ]; then
            docker-compose -f docker-compose.prod.yml logs -f
        else
            docker-compose logs -f
        fi
        ;;
        
    "stop")
        print_status "Stopping COVID-NBA application..."
        if [ "$ENVIRONMENT" = "production" ]; then
            docker-compose -f docker-compose.prod.yml down
        else
            docker-compose down
        fi
        print_success "Application stopped"
        ;;
        
    "clean")
        print_status "Cleaning up Docker resources..."
        if [ "$ENVIRONMENT" = "production" ]; then
            docker-compose -f docker-compose.prod.yml down -v --rmi local
        else
            docker-compose down -v --rmi local
        fi
        docker system prune -f
        print_success "Cleanup completed"
        ;;
        
    *)
        print_error "Unknown action: $ACTION"
        echo "Usage: $0 [environment] [action]"
        echo "  environment: development|production (default: development)"
        echo "  action: build|deploy|test|logs|stop|clean (default: build)"
        echo ""
        echo "Examples:"
        echo "  $0 development build    # Build for development"
        echo "  $0 production deploy    # Deploy to production"
        echo "  $0 development test     # Run tests"
        echo "  $0 production logs      # Show production logs"
        exit 1
        ;;
esac

print_success "Script completed successfully!"
