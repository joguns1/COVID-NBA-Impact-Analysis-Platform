"""
Backend API Tests - Flask Routes and Core Functionality
Tests the main Flask application endpoints and core features.
"""
import pytest
import json
import os
import sys
from unittest.mock import patch, MagicMock
import pandas as pd

# Add backend to path
backend_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, backend_dir)

from app import app


@pytest.fixture
def client():
    """Create a test client for the Flask app."""
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client


class TestFlaskRoutes:
    """Test Flask API routes."""
    
    def test_root_endpoint(self, client):
        """Test the root endpoint returns success message."""
        response = client.get('/')
        assert response.status_code == 200
        data = json.loads(response.data)
        assert "COVID × NBA API is running successfully!" in data['message']
    
    def test_teams_endpoint(self, client):
        """Test teams endpoint returns team list."""
        response = client.get('/teams')
        assert response.status_code == 200
        data = json.loads(response.data)
        assert isinstance(data, list)
        assert len(data) > 0
        # Check if Lakers are in the list
        team_abbrs = [team['abbr'] for team in data]
        assert 'LAL' in team_abbrs
    
    @patch('app.get_team_analysis')
    def test_team_endpoint_success(self, mock_analysis, client):
        """Test individual team endpoint with mocked data."""
        mock_analysis.return_value = {
            'team_stats': [{'player': 'Test Player', 'points': 25.0}],
            'summary': 'Test summary'
        }
        
        response = client.get('/team/LAL')
        assert response.status_code == 200
        data = json.loads(response.data)
        assert 'team_stats' in data
        assert 'summary' in data
    
    def test_team_endpoint_invalid_team(self, client):
        """Test team endpoint with invalid team abbreviation."""
        response = client.get('/team/INVALID')
        assert response.status_code == 500  # Should handle gracefully
    
    @patch('app.get_covid_data')
    @patch('app.analyze_comprehensive_covid_impact')
    def test_covid_summary_endpoint(self, mock_covid_analysis, mock_covid_data, client):
        """Test COVID summary endpoint."""
        mock_covid_data.return_value = pd.DataFrame({
            'date': ['2020-01-01', '2020-01-02'],
            'location': ['US', 'US'],
            'new_cases': [100, 150]
        })
        mock_covid_analysis.return_value = {
            'global_insights': ['Test insight'],
            'data_insights': ['Data insight']
        }
        
        response = client.get('/covid/summary')
        assert response.status_code == 200
        data = json.loads(response.data)
        assert 'analysis' in data
        assert 'chart_path' in data


class TestDataIntegrity:
    """Test data integrity and validation."""
    
    def test_teams_data_structure(self, client):
        """Test that teams data has required structure."""
        response = client.get('/teams')
        data = json.loads(response.data)
        
        for team in data:
            assert 'abbr' in team
            assert 'name' in team
            assert len(team['abbr']) == 3  # NBA team codes are 3 letters
            assert len(team['name']) > 0
    
    @patch('app.get_team_analysis')
    def test_team_data_contains_required_fields(self, mock_analysis, client):
        """Test team analysis contains required data fields."""
        mock_analysis.return_value = {
            'team_stats': [
                {'player': 'LeBron James', 'PPG': 25.0, 'RPG': 8.0, 'APG': 7.0}
            ],
            'summary': 'Lakers analysis'
        }
        
        response = client.get('/team/LAL')
        data = json.loads(response.data)
        
        assert 'team_stats' in data
        assert 'summary' in data
        assert isinstance(data['team_stats'], list)
        assert isinstance(data['summary'], str)


class TestErrorHandling:
    """Test error handling and edge cases."""
    
    def test_nonexistent_route(self, client):
        """Test that nonexistent routes return 404."""
        response = client.get('/nonexistent')
        assert response.status_code == 404
    
    @patch('app.get_team_analysis')
    def test_team_analysis_error_handling(self, mock_analysis, client):
        """Test error handling when team analysis fails."""
        mock_analysis.side_effect = Exception("Database error")
        
        response = client.get('/team/LAL')
        assert response.status_code == 500
        data = json.loads(response.data)
        assert 'error' in data
    
    @patch('app.get_covid_data')
    def test_covid_data_error_handling(self, mock_covid_data, client):
        """Test error handling when COVID data fails."""
        mock_covid_data.side_effect = Exception("Data fetch error")
        
        response = client.get('/covid/summary')
        assert response.status_code == 500
        data = json.loads(response.data)
        assert 'error' in data


if __name__ == '__main__':
    pytest.main([__file__])
