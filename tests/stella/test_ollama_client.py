from io import BytesIO
import json
import unittest
from unittest.mock import patch
from src.stella.ollama_client import list_model_name

mock_qwen_model_data_multi = BytesIO(b"""
{
    "models": [
        {"name": "qwen3:0.6b"},
        {"name": "qwen3:1.7b"}
    ]
}

""")
# so we're replacing "src.stella.ollama_client.urllib.request.urlopen" with mock_get_request
@patch("src.stella.ollama_client.urllib.request.urlopen")
def test_list_model_name_multi(mock_get_request) -> None:
  
  # Arrange 
  # this is how we connect the mock with the fake data
  mock_get_request.return_value = mock_qwen_model_data_multi
  expected = ["qwen3:0.6b", "qwen3:1.7b"]
  # Act
  actual = list_model_name()
  print(actual)
  #Assert
  assert actual == expected

mock_qwen_model_data_single = BytesIO(b"""
{
  "models": [
      {"name": "qwen3:0.6b"}
  ]
}
""")

@patch("src.stella.ollama_client.urllib.request.urlopen")
def test_list_model_name_single(mock_get_request) -> None:
  # arrange
  mock_get_request.return_value = mock_qwen_model_data_single
  expected = ["qwen3:0.6b"]

  # act
  actual = list_model_name()

  # assert
  assert(actual == expected)


mock_qwen_model_data_none = BytesIO(b"""
{
    "models" :[]
}
""")

@patch("src.stella.ollama_client.urllib.request.urlopen")
def test_list_model_name_none(mock_get_request) -> None:
  # arrange
  mock_get_request.return_value = mock_qwen_model_data_none
  expected = []
  # act
  actual = list_model_name()
  # assert
  assert actual == expected