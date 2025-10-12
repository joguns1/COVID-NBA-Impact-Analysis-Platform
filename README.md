# 🏀🦠 COVID-NBA Impact Analysis Platform

A comprehensive full-stack web application analyzing the impact of COVID-19 on NBA basketball performance, featuring real-time data visualization, team analytics, and pandemic trends analysis.

## 📋 Table of Contents

- [Overview](#overview)
- [Features](#features)
- [Technology Stack](#technology-stack)
- [Project Structure](#project-structure)
- [Installation & Setup](#installation--setup)
- [Environment Variables](#environment-variables)
- [API Documentation](#api-documentation)
- [Data Sources](#data-sources)
- [Testing](#testing)
- [Development](#development)
- [Deployment](#deployment)
- [Contributing](#contributing)
- [License](#license)

## 🌟 Overview

The COVID-NBA Impact Analysis Platform is an advanced data analytics application that examines how the COVID-19 pandemic affected NBA team and player performance from 2018-2023. The platform combines real-world COVID statistics with authentic NBA data to provide comprehensive insights into basketball's evolution during the pandemic era.

### Key Highlights

- **Real Data Integration**: Utilizes authentic NBA statistics from official API and COVID data from Our World in Data
- **150+ Excel Workbooks**: Comprehensive team data across 30 NBA teams over 5 seasons
- **Advanced Visualizations**: 4-panel dashboard charts with calculated averages (PPG, RPG, APG)
- **Global COVID Context**: Analysis across 11 countries/regions including US, UK, Canada, and more
- **Priority Data System**: Excel workbooks → Cache → API → Enhanced fallback architecture

## ✨ Features

### 🏀 NBA Analytics

- **Team Performance Dashboard**: Interactive team selection with ESPN logo integration
- **Player Trend Analysis**: Individual player statistics with Games Played (GP) based calculations
- **Multi-Season Comparison**: 2018-19 through 2022-23 season analysis
- **Real Statistics**: Authentic data from NBA.com via nba-api library
- **Enhanced Visualizations**: 4-panel charts showing team performance and player trends

### 🦠 COVID Impact Analysis

- **Global Pandemic Context**: Comprehensive COVID-19 timeline and impact assessment
- **11-Country Analysis**: USA, UK, Canada, China, India, Brazil, Russia, Japan, Germany, France, and worldwide data
- **Real COVID Data**: 98MB dataset from Our World in Data (429,435+ records)
- **NBA-Specific Impact**: Analysis of league suspensions, bubble play, and performance changes

### 🎨 User Interface

- **Responsive Design**: Modern React-based interface with CSS Grid layouts
- **Team Logo Dashboard**: ESPN logo integration with fallback systems
- **Interactive Navigation**: Smooth routing between NBA teams and COVID trends
- **Real-time Loading**: Dynamic data fetching with loading states

### 📊 Data Management

- **Priority System**: Excel-first data loading for reliability
- **Cache Management**: Efficient data storage and retrieval
- **Error Handling**: Comprehensive fallback mechanisms
- **Data Validation**: Input sanitization and error checking

## 🛠 Technology Stack

### Backend

- **Framework**: Flask (Python 3.10+)
- **APIs**: NBA API, Our World in Data COVID API
- **Data Processing**: Pandas, NumPy
- **Visualization**: Matplotlib, Seaborn
- **Database**: Excel workbooks (150+ files)
- **Testing**: pytest (24+ test cases)

### Frontend

- **Framework**: React 18.3.1
- **Routing**: React Router DOM 7.9.3
- **Styling**: CSS3 with Grid/Flexbox
- **HTTP Client**: Axios 1.12.2
- **Charts**: Recharts 3.2.1
- **Testing**: Jest + React Testing Library (70+ test cases)

### Development Tools

- **Containerization**: Docker
- **Version Control**: Git
- **Code Quality**: ESLint, Prettier
- **Testing**: Comprehensive test suites for both frontend and backend

## 📁 Project Structure

```
CoureProject/
├── 📁 backend/                     # Flask API server
│   ├── 📁 analysis/                # Data analysis modules
│   │   ├── covid_analysis.py       # COVID data processing & analysis
│   │   ├── nba_analysis.py         # NBA statistics analysis
│   │   ├── visualizations.py       # Chart generation
│   │   ├── combined_analysis.py    # Integrated analysis
│   │   └── teams_mapping.py        # Team abbreviation mapping
│   ├── 📁 services/                # Data service layer
│   │   ├── covid_data.py           # COVID data loading service
│   │   ├── excel_data.py           # Excel workbook handling
│   │   ├── nba.py                  # NBA API integration
│   │   └── covid.py                # COVID API integration
│   ├── 📁 data/                    # Data storage
│   │   ├── excel/                  # NBA Excel workbooks (150 files)
│   │   │   ├── NBA_Stats_2018_19.xlsx
│   │   │   ├── NBA_Stats_2019_20.xlsx
│   │   │   ├── NBA_Stats_2020_21.xlsx
│   │   │   ├── NBA_Stats_2021_22.xlsx
│   │   │   └── NBA_Stats_2022_23.xlsx
│   │   └── covid/                  # COVID Excel workbooks (5 files)
│   │       ├── COVID_Data_2018-19.xlsx
│   │       ├── COVID_Data_2019-20.xlsx
│   │       ├── COVID_Data_2020-21.xlsx
│   │       ├── COVID_Data_2021-22.xlsx
│   │       └── COVID_Data_2022-23.xlsx
│   ├── 📁 static/                  # Generated charts and assets
│   │   ├── charts/                 # Team and player visualizations
│   │   └── plots/                  # COVID trend charts
│   ├── 📁 tests/                   # Backend test suite
│   │   ├── test_api_routes.py      # API endpoint tests
│   │   ├── test_covid_analysis.py  # COVID analysis tests
│   │   ├── test_basic_functionality.py
│   │   └── test_modules.py         # Module structure tests
│   ├── app.py                      # Flask application entry point
│   ├── requirements.txt            # Python dependencies
│   ├── pytest.ini                 # Test configuration
│   └── Dockerfile                 # Container configuration
├── 📁 frontend/                    # React web application
│   ├── 📁 public/                  # Static assets
│   │   └── index.html              # HTML template
│   ├── 📁 src/                     # React source code
│   │   ├── 📁 components/          # React components
│   │   │   └── TeamDashboard.js    # Main team selection component
│   │   ├── 📁 pages/               # Page components
│   │   │   └── CovidDashboard.js   # COVID trends page
│   │   ├── 📁 tests/               # Frontend test suite
│   │   │   ├── App.test.js         # App routing tests
│   │   │   ├── TeamDashboard.test.js # Component tests
│   │   │   ├── CovidDashboard.test.js
│   │   │   ├── Integration.test.js # E2E tests
│   │   │   ├── Utils.test.js       # Utility tests
│   │   │   └── setupTests.js       # Test configuration
│   │   ├── App.js                  # Main application component
│   │   ├── index.js                # React entry point
│   │   ├── config.js               # API configuration
│   │   └── *.css                   # Styling files
│   ├── package.json                # Node.js dependencies
│   └── package-lock.json           # Dependency lock file
├── CLEANUP_REPORT.md               # Code cleanup documentation
└── README.md                       # Project documentation (this file)
```

## ⚙️ Installation & Setup

### Prerequisites

- **Python 3.10+**
- **Node.js 16+**
- **npm 8+**
- **Git**

### Backend Setup

1. **Clone the repository**

   ```bash
   git clone <repository-url>
   cd CoureProject/backend
   ```

2. **Create virtual environment**

   ```bash
   python -m venv .venv
   .venv\Scripts\activate  # Windows
   # source .venv/bin/activate  # macOS/Linux
   ```

3. **Install dependencies**

   ```bash
   pip install -r requirements.txt
   ```

4. **Initialize data**

   ```bash
   python update_real_stats.py    # Generate NBA workbooks
   python update_covid_data.py    # Generate COVID workbooks
   ```

5. **Configure environment variables**

   Copy the example environment file and modify as needed:

   ```bash
   cp .env.example .env
   ```

   Edit `.env` file with your preferred settings:

   ```env
   # Flask Application Settings
   FLASK_HOST=127.0.0.1
   FLASK_PORT=5000
   FLASK_DEBUG=True

   # API Base URL (used for chart URLs)
   API_BASE_URL=http://127.0.0.1:5000

   # COVID Data Sources
   COVID_OWID_API_URL=https://raw.githubusercontent.com/owid/covid-19-data/master/public/data/owid-covid-data.csv
   COVID_JOHNS_HOPKINS_API_URL=https://raw.githubusercontent.com/CSSEGISandData/COVID-19/master/csse_covid_19_data/csse_covid_19_time_series/time_series_covid19_confirmed_global.csv
   COVID_OURWORLD_URL=https://covid.ourworldindata.org/data/owid-covid-data.csv

   # Request Timeout Settings
   API_TIMEOUT=30
   ```

6. **Run the Flask server**
   ```bash
   python app.py
   ```
   Server runs on `http://localhost:5000`

### Frontend Setup

1. **Navigate to frontend directory**

   ```bash
   cd ../frontend
   ```

2. **Install dependencies**

   ```bash
   npm install
   ```

3. **Configure environment variables**

   Copy the example environment file and modify as needed:

   ```bash
   cp .env.example .env
   ```

   Edit `.env` file with your preferred settings:

   ```env
   # Backend API Configuration
   REACT_APP_API_BASE_URL=http://127.0.0.1:5000

   # External Services
   REACT_APP_ESPN_LOGO_BASE_URL=https://a.espncdn.com/i/teamlogos/nba/500
   REACT_APP_FIVESTORE_LOGO_BASE_URL=https://logos.fivestore.digital/nba
   REACT_APP_NBA_LOGO_BASE_URL=https://cdn.nba.com/logos/nba
   ```

4. **Start development server**
   ```bash
   npm start
   ```
   Application runs on `http://localhost:3000`

### Docker Setup (Alternative)

```bash
# Backend
cd backend
docker build -t covid-nba-backend .
docker run -p 5000:5000 covid-nba-backend

# Frontend
cd frontend
docker build -t covid-nba-frontend .
docker run -p 3000:3000 covid-nba-frontend
```

## � Environment Variables

The application uses environment variables to manage configuration settings securely. All sensitive information and configurable endpoints are stored in `.env` files.

### Backend Environment Variables

Located in `backend/.env`:

| Variable                      | Description                                     | Default Value                                                                                                                                            | Required |
| ----------------------------- | ----------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------- | -------- |
| `FLASK_HOST`                  | Flask server host address                       | `127.0.0.1`                                                                                                                                              | No       |
| `FLASK_PORT`                  | Flask server port                               | `5000`                                                                                                                                                   | No       |
| `FLASK_DEBUG`                 | Enable Flask debug mode                         | `True`                                                                                                                                                   | No       |
| `API_BASE_URL`                | Base URL for API endpoints (used in chart URLs) | `http://127.0.0.1:5000`                                                                                                                                  | No       |
| `COVID_OWID_API_URL`          | Our World in Data COVID API endpoint            | `https://raw.githubusercontent.com/owid/covid-19-data/master/public/data/owid-covid-data.csv`                                                            | No       |
| `COVID_JOHNS_HOPKINS_API_URL` | Johns Hopkins COVID data API endpoint           | `https://raw.githubusercontent.com/CSSEGISandData/COVID-19/master/csse_covid_19_data/csse_covid_19_time_series/time_series_covid19_confirmed_global.csv` | No       |
| `COVID_OURWORLD_URL`          | Alternative Our World in Data endpoint          | `https://covid.ourworldindata.org/data/owid-covid-data.csv`                                                                                              | No       |
| `API_TIMEOUT`                 | Request timeout for external APIs (seconds)     | `30`                                                                                                                                                     | No       |

### Frontend Environment Variables

Located in `frontend/.env`:

| Variable                            | Description                       | Default Value                               | Required |
| ----------------------------------- | --------------------------------- | ------------------------------------------- | -------- |
| `REACT_APP_API_BASE_URL`            | Backend API base URL              | `http://127.0.0.1:5000`                     | No       |
| `REACT_APP_ESPN_LOGO_BASE_URL`      | ESPN team logos API endpoint      | `https://a.espncdn.com/i/teamlogos/nba/500` | No       |
| `REACT_APP_FIVESTORE_LOGO_BASE_URL` | Fivestore team logos API endpoint | `https://logos.fivestore.digital/nba`       | No       |
| `REACT_APP_NBA_LOGO_BASE_URL`       | NBA official logos API endpoint   | `https://cdn.nba.com/logos/nba`             | No       |

### Setup Instructions

1. **Backend Setup**:

   ```bash
   cd backend
   cp .env.example .env
   # Edit .env file with your preferred configuration
   ```

2. **Frontend Setup**:
   ```bash
   cd frontend
   cp .env.example .env
   # Edit .env file with your preferred configuration
   ```

### Security Notes

- ⚠️ **Never commit `.env` files to version control**
- ✅ Use `.env.example` files to document required variables
- ✅ Environment variables are automatically loaded using `python-dotenv`
- ✅ All external API endpoints are configurable for different environments
- ✅ React environment variables must be prefixed with `REACT_APP_`

### Production Deployment

For production environments, set these variables using your hosting platform's environment variable system:

- **Heroku**: `heroku config:set VARIABLE_NAME=value`
- **AWS**: Use AWS Parameter Store or environment variables
- **Docker**: Use environment files or `-e` flags
- **Vercel**: Configure in dashboard or `vercel.json`

## �🔌 API Documentation

### Base URL

```
http://localhost:5000
```

### Endpoints

#### NBA Analysis

**Get Team Analysis**

```http
GET /nba/{team_abbr}
```

Returns comprehensive team performance analysis including wins, losses, field goal percentages, and COVID impact assessment.

**Example Response:**

```json
{
  "team": {
    "full_name": "Los Angeles Lakers",
    "abbreviation": "LAL"
  },
  "seasons_data": {
    "2020-21": {
      "wins": 42,
      "losses": 30,
      "fg_pct": 0.471,
      "covid_impact": "Significant disruption due to bubble play"
    }
  },
  "summary": "Lakers adapted well to pandemic conditions...",
  "chart_url": "/static/charts/LAL_team.png"
}
```

**Get Player Trends**

```http
GET /nba/{team_abbr}/players
```

Returns player-specific statistics with calculated averages based on Games Played.

**Combined Dashboard**

```http
GET /combined/{team_abbr}
```

Returns both team and player analysis in a single request for dashboard display.

#### COVID Analysis

**Get COVID Summary**

```http
GET /covid/summary
```

Returns comprehensive COVID-19 impact analysis with global context and NBA-specific insights.

**Example Response:**

```json
{
  "insights": {
    "subtitle": "Analyzing COVID-19's impact on professional basketball",
    "highlight": "The pandemic reshaped the NBA landscape permanently"
  },
  "enhanced_analysis": {
    "comprehensive_analysis": {
      "global_context": "COVID-19 emerged as a global pandemic...",
      "pandemic_timeline": "March 2020: WHO declares pandemic...",
      "nba_impact": "The NBA was among the first leagues to suspend..."
    }
  },
  "visualization_url": "/static/plots/covid_trends.png"
}
```

#### Static Assets

**Team Charts**

```http
GET /static/charts/{team_abbr}_team.png
GET /static/charts/{team_abbr}_players.png
```

**COVID Visualizations**

```http
GET /static/plots/covid_trends.png
```

### Supported Teams

All 30 NBA teams are supported:

- **ATL** - Atlanta Hawks
- **BOS** - Boston Celtics
- **BKN** - Brooklyn Nets
- **CHA** - Charlotte Hornets
- **CHI** - Chicago Bulls
- **CLE** - Cleveland Cavaliers
- **DAL** - Dallas Mavericks
- **DEN** - Denver Nuggets
- **DET** - Detroit Pistons
- **GSW** - Golden State Warriors
- **HOU** - Houston Rockets
- **IND** - Indiana Pacers
- **LAC** - LA Clippers
- **LAL** - Los Angeles Lakers
- **MEM** - Memphis Grizzlies
- **MIA** - Miami Heat
- **MIL** - Milwaukee Bucks
- **MIN** - Minnesota Timberwolves
- **NOP** - New Orleans Pelicans
- **NYK** - New York Knicks
- **OKC** - Oklahoma City Thunder
- **ORL** - Orlando Magic
- **PHI** - Philadelphia 76ers
- **PHX** - Phoenix Suns
- **POR** - Portland Trail Blazers
- **SAC** - Sacramento Kings
- **SAS** - San Antonio Spurs
- **TOR** - Toronto Raptors
- **UTA** - Utah Jazz
- **WAS** - Washington Wizards

## 📊 Data Sources

### NBA Statistics

- **Primary Source**: Official NBA API via nba-api Python library
- **Coverage**: 2018-19 through 2022-23 seasons
- **Data Points**: Team records, player statistics, games played, averages
- **Update Frequency**: Real-time API calls with Excel backup

### COVID-19 Data

- **Primary Source**: Our World in Data COVID-19 dataset
- **Coverage**: 11 countries/regions including USA, UK, Canada
- **Data Points**: Cases, deaths, vaccination rates, policy responses
- **Data Volume**: 98MB, 429,435+ records

### Team Information

- **Logos**: ESPN CDN with fallback systems
- **Mappings**: Custom team abbreviation handling (NOP→no, GSW→gs)
- **Validation**: 30 official NBA team codes

## 🧪 Testing

### Backend Testing (pytest)

```bash
cd backend
pytest tests/ -v
```

**Test Coverage:**

- ✅ **22/24 tests passing** (91.7% success rate)
- API endpoint testing
- Data analysis functionality
- Module structure validation
- Error handling scenarios

**Test Files:**

- `test_api_routes.py` - Flask API endpoints
- `test_covid_analysis.py` - COVID data processing
- `test_basic_functionality.py` - Core functionality
- `test_modules.py` - Module imports and structure

### Frontend Testing (Jest)

```bash
cd frontend
npm test
```

**Test Coverage:**

- Component rendering and props
- User interactions and events
- API integration testing
- Routing and navigation
- Error handling and loading states

**Test Files:**

- `App.test.js` - Application routing (10 tests)
- `TeamDashboard.test.js` - Team selection component (20 tests)
- `CovidDashboard.test.js` - COVID trends page (15 tests)
- `Integration.test.js` - End-to-end workflows (10 tests)
- `Utils.test.js` - Utility functions (15 tests)

### Coverage Reports

```bash
# Backend coverage
pytest tests/ --cov=analysis --cov=services --cov-report=html

# Frontend coverage
npm run test:coverage
```

## 🔧 Development

### Development Workflow

1. **Feature Development**

   ```bash
   git checkout -b feature/new-feature
   # Make changes
   git commit -m "Add new feature"
   git push origin feature/new-feature
   ```

2. **Testing**

   ```bash
   # Backend tests
   cd backend && pytest tests/

   # Frontend tests
   cd frontend && npm test
   ```

3. **Code Quality**

   ```bash
   # Python formatting
   black analysis/ services/

   # JavaScript formatting
   npx prettier --write src/
   ```

### Adding New Teams

1. Update team mapping in `analysis/teams_mapping.py`
2. Add team logo handling in `TeamDashboard.js`
3. Generate Excel workbooks with `update_real_stats.py`
4. Test with new team abbreviation

### Adding New Visualizations

1. Create visualization function in `analysis/visualizations.py`
2. Add API endpoint in `app.py`
3. Update frontend to display new charts
4. Add tests for new functionality

### Data Updates

**NBA Data Refresh:**

```bash
python update_real_stats.py --teams LAL,BOS --seasons 2023-24
```

**COVID Data Refresh:**

```bash
python update_covid_data.py --countries US,UK,CA
```

## 🚀 Deployment

### Production Setup

1. **Environment Variables**

   ```bash
   export FLASK_ENV=production
   export NBA_API_KEY=your_api_key
   export COVID_API_KEY=your_api_key
   ```

2. **Build Frontend**

   ```bash
   cd frontend
   npm run build
   ```

3. **Production Server**
   ```bash
   cd backend
   gunicorn -w 4 -b 0.0.0.0:5000 app:app
   ```

### Docker Deployment

```bash
# Build images
docker-compose build

# Run services
docker-compose up -d

# Scale services
docker-compose up --scale backend=3 --scale frontend=2
```

### Cloud Deployment

The application is designed for deployment on:

- **AWS**: EC2, ECS, Lambda
- **Google Cloud**: App Engine, Cloud Run
- **Azure**: App Service, Container Instances
- **Heroku**: Web dynos with buildpacks

## 📈 Performance Optimization

### Backend Optimizations

- **Caching**: Excel data caching for faster API responses
- **Priority Loading**: Excel → Cache → API → Fallback data hierarchy
- **Async Processing**: Background data updates
- **Connection Pooling**: Efficient database connections

### Frontend Optimizations

- **Code Splitting**: React.lazy for component loading
- **Image Optimization**: ESPN logo caching
- **Bundle Optimization**: Webpack optimizations
- **API Caching**: Request deduplication

## 🔒 Security Considerations

- **Input Validation**: Team abbreviation sanitization
- **CORS Configuration**: Restricted origin policies
- **API Rate Limiting**: NBA API request throttling
- **Error Handling**: Secure error messages
- **Data Privacy**: No personal information storage

## 🛠 Troubleshooting

### Common Issues

**Backend Issues:**

```bash
# NBA API connection errors
python -c "from nba_api.stats.endpoints import teamgamelog; print('API connected')"

# Excel file permissions
chmod 644 data/excel/*.xlsx

# Missing dependencies
pip install -r requirements.txt --upgrade
```

**Frontend Issues:**

```bash
# Port conflicts
export PORT=3001 && npm start

# Package conflicts
rm -rf node_modules package-lock.json && npm install

# CORS errors (check backend CORS configuration)
```

### Debug Mode

**Backend Debug:**

```bash
export FLASK_DEBUG=1
python app.py
```

**Frontend Debug:**

```bash
npm start  # Development mode includes debugging
```

## 📝 Contributing

### Contribution Guidelines

1. **Fork the repository**
2. **Create a feature branch**
3. **Write tests for new functionality**
4. **Ensure all tests pass**
5. **Submit a pull request**

### Code Standards

- **Python**: PEP 8 compliance, type hints
- **JavaScript**: ESLint configuration, Prettier formatting
- **Comments**: Comprehensive documentation
- **Testing**: Minimum 80% code coverage

### Issue Reporting

When reporting issues, include:

- **Environment details** (OS, Python/Node versions)
- **Steps to reproduce**
- **Expected vs actual behavior**
- **Error messages and stack traces**

## Acknowledgments

- **NBA API**: Official NBA statistics
- **Our World in Data**: COVID-19 dataset
- **ESPN**: Team logos and branding
- **React Community**: Frontend frameworks
- **Flask Community**: Backend frameworks

## Support

For support and questions:

- **Documentation**: Check this README and inline code comments
- **Issues**: Submit GitHub issues for bugs and feature requests
- **Testing**: Run test suites to verify functionality

---

**Built with ❤️ for basketball analytics and pandemic research**

_Last Updated: October 2025_
