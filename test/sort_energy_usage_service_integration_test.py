from unittest.mock import patch
import pytest
import logging
from sort_energy_usage_service import order_by_energy_usage

@patch('sort_energy_usage_service.get_usage_data')
def test_get_usage_data_and_sort_it(mock_get_usage_data):
    usage = { 
        'data': [
            {'Concepto': 'A', 'Valor': '100'},
            {'Concepto': 'C', 'Valor': '300'},
            {'Concepto': 'D', 'Valor': '200'},
            {'Concepto': 'B', 'Valor': '400'},
        ]
                  
    }

    mock_get_usage_data.return_value = usage
    mocked_usage = mock_get_usage_data()
    sorted_usage = order_by_energy_usage(mocked_usage['data'])

    assert len(sorted_usage) == 3
    assert sorted_usage[0]['Concepto'] == 'B'
    assert sorted_usage[1]['Concepto'] == 'C'
    assert sorted_usage[2]['Concepto'] == 'D'

@patch('sort_energy_usage_service.get_usage_data')
def test_invalid_data_received(mock_get_usage_data):
    data_with_invalid_number = {
      'data':
        [
          {'Concepto': 'A', 'Valor': '100'},
          {'Concepto': 'B', 'Valor': 'invalid_number'},
          {'Concepto': 'C', 'Valor': '300'},
        ]
    }

    mock_get_usage_data.return_value = data_with_invalid_number
    mocked_usage = mock_get_usage_data()

    with pytest.raises(ValueError) as exc_info:
        order_by_energy_usage(mocked_usage['data'])

    invalid_number_error = "invalid literal for int() with base 10: 'invalid_number'"

    assert invalid_number_error in str(exc_info.value)

@patch('sort_energy_usage_service.get_usage_data')
def test_url_returns_none(mock_get_usage_data):
    mock_get_usage_data.return_value = None

    with pytest.raises(AttributeError) as exc_info:
        order_by_energy_usage(mock_get_usage_data())
    invalid_type_error = "Data is None"
    assert invalid_type_error in str(exc_info.value)
