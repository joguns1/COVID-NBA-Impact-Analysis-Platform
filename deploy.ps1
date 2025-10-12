# COVID-NBA Deployment Script for Windows PowerShell
# This script builds and deploys the containerized application

param(
    [string]$Environment = "development",
    [string]$Action = "build"
)

# Function to print colored output
function Write-Status {
    param([string]$Message)
    Write-Host "[INFO] $Message" -ForegroundColor Blue
}

function Write-Success {
    param([string]$Message)
    Write-Host "[SUCCESS] $Message" -ForegroundColor Green
}

function Write-Warning {
    param([string]$Message)
    Write-Host "[WARNING] $Message" -ForegroundColor Yellow
}

function Write-Error {
    param([string]$Message)
    Write-Host "[ERROR] $Message" -ForegroundColor Red
}

Write-Host "🏀 COVID-NBA Deployment Script" -ForegroundColor Cyan
Write-Host "=================================" -ForegroundColor Cyan

# Check if Docker is running
try {
    docker info | Out-Null
    Write-Success "Docker is running"
} catch {
    Write-Error "Docker is not running. Please start Docker Desktop and try again."
    exit 1
}

Write-Status "Environment: $Environment"
Write-Status "Action: $Action"

switch ($Action) {
    "build" {
        Write-Status "Building COVID-NBA application..."
        
        if ($Environment -eq "production") {
            Write-Status "Building for production..."
            docker-compose -f docker-compose.prod.yml build --no-cache
        } else {
            Write-Status "Building for development..."
            docker-compose build --no-cache
        }
        
        if ($LASTEXITCODE -eq 0) {
            Write-Success "Build completed successfully!"
        } else {
            Write-Error "Build failed!"
            exit 1
        }
    }
    
    "deploy" {
        Write-Status "Deploying COVID-NBA application..."
        
        # Stop any existing containers
        Write-Status "Stopping existing containers..."
        if ($Environment -eq "production") {
            docker-compose -f docker-compose.prod.yml down 2>$null
        } else {
            docker-compose down 2>$null
        }
        
        # Start the application
        Write-Status "Starting containers..."
        if ($Environment -eq "production") {
            docker-compose -f docker-compose.prod.yml up -d
        } else {
            docker-compose up -d
        }
        
        if ($LASTEXITCODE -eq 0) {
            # Wait for services to be healthy
            Write-Status "Waiting for services to be healthy..."
            Start-Sleep -Seconds 30
            
            # Check backend health
            try {
                $response = Invoke-WebRequest -Uri "http://localhost:5000/health" -TimeoutSec 10
                if ($response.StatusCode -eq 200) {
                    Write-Success "Backend is healthy"
                }
            } catch {
                Write-Warning "Backend health check failed"
            }
            
            # Check frontend health
            try {
                $response = Invoke-WebRequest -Uri "http://localhost:80/health" -TimeoutSec 10
                if ($response.StatusCode -eq 200) {
                    Write-Success "Frontend is healthy"
                }
            } catch {
                Write-Warning "Frontend health check failed"
            }
            
            Write-Success "Deployment completed!"
            Write-Status "Application is running at:"
            if ($Environment -eq "production") {
                Write-Status "  Frontend: http://localhost"
                Write-Status "  Backend API: http://localhost/api"
            } else {
                Write-Status "  Frontend: http://localhost"
                Write-Status "  Backend API: http://localhost:5000"
            }
        } else {
            Write-Error "Deployment failed!"
            exit 1
        }
    }
    
    "test" {
        Write-Status "Running tests..."
        
        # Backend tests
        Write-Status "Running backend tests..."
        Set-Location backend
        python -m pytest tests/ -v
        if ($LASTEXITCODE -eq 0) {
            Write-Success "Backend tests passed"
        } else {
            Write-Error "Backend tests failed"
            Set-Location ..
            exit 1
        }
        Set-Location ..
        
        # Frontend tests
        Write-Status "Running frontend tests..."
        Set-Location frontend
        npm test -- --coverage --watchAll=false
        if ($LASTEXITCODE -eq 0) {
            Write-Success "Frontend tests passed"
        } else {
            Write-Error "Frontend tests failed"
            Set-Location ..
            exit 1
        }
        Set-Location ..
        
        Write-Success "All tests passed!"
    }
    
    "logs" {
        Write-Status "Showing application logs..."
        if ($Environment -eq "production") {
            docker-compose -f docker-compose.prod.yml logs -f
        } else {
            docker-compose logs -f
        }
    }
    
    "stop" {
        Write-Status "Stopping COVID-NBA application..."
        if ($Environment -eq "production") {
            docker-compose -f docker-compose.prod.yml down
        } else {
            docker-compose down
        }
        Write-Success "Application stopped"
    }
    
    "clean" {
        Write-Status "Cleaning up Docker resources..."
        if ($Environment -eq "production") {
            docker-compose -f docker-compose.prod.yml down -v --rmi local
        } else {
            docker-compose down -v --rmi local
        }
        docker system prune -f
        Write-Success "Cleanup completed"
    }
    
    default {
        Write-Error "Unknown action: $Action"
        Write-Host "Usage: .\deploy.ps1 [-Environment <environment>] [-Action <action>]" -ForegroundColor White
        Write-Host "  Environment: development|production (default: development)" -ForegroundColor White
        Write-Host "  Action: build|deploy|test|logs|stop|clean (default: build)" -ForegroundColor White
        Write-Host "" -ForegroundColor White
        Write-Host "Examples:" -ForegroundColor White
        Write-Host "  .\deploy.ps1 -Environment development -Action build    # Build for development" -ForegroundColor White
        Write-Host "  .\deploy.ps1 -Environment production -Action deploy    # Deploy to production" -ForegroundColor White
        Write-Host "  .\deploy.ps1 -Action test                              # Run tests" -ForegroundColor White
        Write-Host "  .\deploy.ps1 -Environment production -Action logs      # Show production logs" -ForegroundColor White
        exit 1
    }
}

Write-Success "Script completed successfully!"
