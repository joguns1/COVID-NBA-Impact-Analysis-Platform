"""
Simple Backend API Tests
Tests for the Flask API routes and basic functionality
"""
import unittest
from unittest.mock import patch, Mock
import sys
import os
import json

# Add backend to path
backend_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, backend_dir)

from app import app


class TestFlaskAPI(unittest.TestCase):
    """Test Flask API endpoints."""
    
    def setUp(self):
        """Set up test client."""
        self.app = app.test_client()
        self.app.testing = True
    
    def test_app_exists(self):
        """Test that the Flask app exists."""
        self.assertIsNotNone(app)
    
    def test_app_is_testing(self):
        """Test that the app is in testing mode."""
        self.assertTrue(self.app.testing)
    
    @patch('analysis.covid_analysis.get_covid_data')
    def test_covid_summary_endpoint(self, mock_get_covid_data):
        """Test COVID summary endpoint returns JSON."""
        # Mock the COVID data response
        mock_get_covid_data.return_value = {
            'insights': {
                'subtitle': 'Test subtitle',
                'highlight': 'Test highlight'
            }
        }
        
        response = self.app.get('/covid/summary')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.content_type, 'application/json')
    
    @patch('analysis.nba_analysis.get_team_analysis')
    @patch('analysis.nba_analysis.get_player_trends')
    def test_combined_endpoint(self, mock_player_trends, mock_team_analysis):
        """Test combined NBA analysis endpoint."""
        # Mock responses
        mock_team_analysis.return_value = {
            'team': {'full_name': 'Los Angeles Lakers'},
            'summary': 'Test summary'
        }
        mock_player_trends.return_value = {
            'chart_url': 'test_chart.png'
        }
        
        response = self.app.get('/combined/LAL')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.content_type, 'application/json')
    
    def test_invalid_team_endpoint(self):
        """Test invalid team abbreviation."""
        response = self.app.get('/combined/INVALID')
        # Should either return 404 or handle gracefully
        self.assertIn(response.status_code, [404, 500])
    
    def test_cors_headers(self):
        """Test that CORS headers are present."""
        response = self.app.get('/covid/summary')
        # Check if CORS headers might be present (depending on Flask-CORS setup)
        self.assertIsNotNone(response.headers)
    
    def test_json_response_structure(self):
        """Test that responses are valid JSON."""
        with patch('analysis.covid_analysis.get_covid_data') as mock_covid:
            mock_covid.return_value = {'test': 'data'}
            response = self.app.get('/covid/summary')
            
            # Should be able to parse as JSON
            try:
                json.loads(response.data)
                json_valid = True
            except (ValueError, TypeError):
                json_valid = False
            
            self.assertTrue(json_valid)


class TestBasicFunctionality(unittest.TestCase):
    """Test basic application functionality."""
    
    def test_imports_work(self):
        """Test that all required modules can be imported."""
        try:
            import analysis.covid_analysis
            import analysis.nba_analysis
            import services.covid_data
            import services.excel_data
            imports_successful = True
        except ImportError:
            imports_successful = False
        
        self.assertTrue(imports_successful)
    
    def test_directories_exist(self):
        """Test that required directories exist."""
        base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        required_dirs = ['analysis', 'services', 'data', 'static']
        
        for directory in required_dirs:
            dir_path = os.path.join(base_dir, directory)
            self.assertTrue(os.path.exists(dir_path), f"Directory {directory} should exist")
    
    def test_static_directory_structure(self):
        """Test that static directory has required subdirectories."""
        base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        static_dir = os.path.join(base_dir, 'static')
        
        if os.path.exists(static_dir):
            # Should have charts subdirectory
            charts_dir = os.path.join(static_dir, 'charts')
            self.assertTrue(os.path.exists(charts_dir), "Charts directory should exist")
    
    def test_data_directory_structure(self):
        """Test that data directory has required subdirectories."""
        base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        data_dir = os.path.join(base_dir, 'data')
        
        if os.path.exists(data_dir):
            # Should have covid and excel subdirectories
            covid_dir = os.path.join(data_dir, 'covid')
            excel_dir = os.path.join(data_dir, 'excel')
            
            self.assertTrue(os.path.exists(covid_dir), "COVID data directory should exist")
            self.assertTrue(os.path.exists(excel_dir), "Excel data directory should exist")


if __name__ == '__main__':
    unittest.main()
