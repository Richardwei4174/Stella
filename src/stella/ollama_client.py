"""
Get model information from ollama

"""

import urllib.request
import json

url = "http://localhost:11434/api/tags"


def list_model_name() -> list[str]:
  """
    requires: none
    modifies: none
    effects: none
    return: a list of qwen models names currently downloaded
    throws: urllib.error.URLError
  """
  list_model_name = []
  with urllib.request.urlopen(url) as file:
    raw_data = file.read()
    data = json.loads(raw_data)
    model_info_list = data['models']
    for model in model_info_list:
      list_model_name.append(model["name"])
  return list_model_name    

if __name__ == "__main__":
  print(list_model_name)
