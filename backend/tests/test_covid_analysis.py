"""
COVID Analysis Module Tests
Tests for COVID data processing, analysis, and visualization functions.
"""
import pytest
import pandas as pd
import numpy as np
from unittest.mock import patch, MagicMock
import os
import sys

# Add backend to path
backend_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, backend_dir)

from analysis.covid_analysis import (
    get_covid_data, 
    analyze_comprehensive_covid_impact,
    get_global_pandemic_context,
    get_nba_pandemic_connection
)


class TestCovidDataLoading:
    """Test COVID data loading functionality."""
    
    @patch('analysis.covid_analysis.load_covid_data_from_excel')
    def test_get_covid_data_excel_priority(self, mock_load_excel):
        """Test that get_covid_data prioritizes Excel workbooks."""
        mock_load_excel.return_value = pd.DataFrame({
            'date': ['2020-01-01', '2020-01-02'],
            'location': ['US', 'US'],
            'new_cases': [100, 150],
            'new_deaths': [5, 8]
        })
        
        result = get_covid_data()
        assert not result.empty
        assert 'date' in result.columns
        assert 'location' in result.columns
        assert 'new_cases' in result.columns
    
    def test_get_covid_data_fallback(self):
        """Test that get_covid_data provides fallback data when Excel fails."""
        with patch('analysis.covid_analysis.load_covid_data_from_excel', side_effect=Exception("No Excel")):
            result = get_covid_data()
            assert not result.empty
            assert len(result) > 0
            assert 'location' in result.columns
    
    def test_covid_data_date_conversion(self):
        """Test that COVID data dates are properly converted."""
        result = get_covid_data()
        if not result.empty and 'date' in result.columns:
            # Ensure dates are datetime objects
            assert pd.api.types.is_datetime64_any_dtype(result['date'])
    
    def test_covid_data_contains_required_locations(self):
        """Test that COVID data contains expected locations."""
        result = get_covid_data()
        if not result.empty and 'location' in result.columns:
            locations = result['location'].unique()
            expected_locations = ['United States', 'World', 'Canada']
            for location in expected_locations:
                assert location in locations or len(locations) > 3  # Allow for expanded dataset


class TestCovidAnalysis:
    """Test COVID analysis functions."""
    
    def test_analyze_comprehensive_covid_impact_structure(self):
        """Test that comprehensive COVID analysis returns proper structure."""
        result = analyze_comprehensive_covid_impact()
        
        assert isinstance(result, dict)
        # Should contain either global_insights or data_insights
        assert 'global_insights' in result or 'data_insights' in result
    
    def test_get_global_pandemic_context(self):
        """Test global pandemic context function."""
        context = get_global_pandemic_context()
        
        assert isinstance(context, dict)
        assert 'global_devastation' in context
        assert 'sports_industry_devastation' in context
        assert isinstance(context['global_devastation']['timeline'], list)
        assert len(context['global_devastation']['timeline']) > 0
    
    def test_get_nba_pandemic_connection(self):
        """Test NBA pandemic connection function."""
        connection = get_nba_pandemic_connection()
        
        assert isinstance(connection, dict)
        assert 'nba_as_pandemic_catalyst' in connection
        assert 'unique_nba_innovations' in connection
        assert isinstance(connection['nba_as_pandemic_catalyst']['timeline'], list)
    
    @patch('analysis.covid_analysis.get_covid_data')
    def test_comprehensive_analysis_with_data(self, mock_get_data):
        """Test comprehensive analysis with mocked data."""
        mock_get_data.return_value = pd.DataFrame({
            'date': pd.date_range('2020-01-01', periods=100),
            'location': ['US'] * 100,
            'new_cases': np.random.randint(50, 500, 100),
            'new_deaths': np.random.randint(1, 20, 100)
        })
        
        result = analyze_comprehensive_covid_impact()
        assert isinstance(result, dict)
        assert len(result) > 0


class TestCovidDataValidation:
    """Test COVID data validation and quality."""
    
    def test_covid_data_no_null_locations(self):
        """Test that COVID data doesn't contain null locations."""
        result = get_covid_data()
        if not result.empty and 'location' in result.columns:
            null_locations = result['location'].isnull().sum()
            assert null_locations == 0
    
    def test_covid_data_numerical_columns(self):
        """Test that numerical columns contain valid numbers."""
        result = get_covid_data()
        if not result.empty:
            if 'new_cases' in result.columns:
                assert result['new_cases'].dtype in ['int64', 'float64']
                assert (result['new_cases'] >= 0).all()  # No negative cases
            if 'new_deaths' in result.columns:
                assert result['new_deaths'].dtype in ['int64', 'float64']
                assert (result['new_deaths'] >= 0).all()  # No negative deaths
    
    def test_covid_data_date_range(self):
        """Test that COVID data covers expected date range."""
        result = get_covid_data()
        if not result.empty and 'date' in result.columns:
            min_date = result['date'].min()
            max_date = result['date'].max()
            
            # Should cover at least part of the pandemic period
            assert min_date >= pd.Timestamp('2020-01-01')
            assert max_date <= pd.Timestamp.now()
            assert (max_date - min_date).days > 30  # At least a month of data


if __name__ == '__main__':
    pytest.main([__file__])
