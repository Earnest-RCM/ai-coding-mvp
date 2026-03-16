#### #! DO NOT MODIFY THIS CODE #! ####

import requests

API_BASE_URL = "http://localhost:8000"

def test_api() -> dict:
    """
    Test the API by making a GET request to the test-view endpoint.

    :return: The JSON response from the test-view endpoint.
    :rtype: dict
    """
    response = requests.get(f"{API_BASE_URL}/app/test-view/")
    return response.json()


#### #! END OF DO NOT MODIFY THIS CODE #! ####

# Build your script here.

def get_chart_schema() -> dict:
    """
    Get the chart schema from the API.

    :return: The API response.
    :rtype: dict
    """
    pass

def transform_chart_to_json() -> dict:
    """
    Transform a chart to a JSON object.

    :return: The JSON object of the chart.
    :rtype: dict
    """
    pass

def upload_chart() -> dict:
    """
    Upload a chart to the API.

    :return: The API response.
    :rtype: dict
    """
    pass

def list_charts() -> dict:
    """
    List all the charts in the API.

    :return: The API response.
    :rtype: dict
    """
    pass

def code_chart() -> dict:
    """
    Code a chart using the API.

    :return: The API response.
    :rtype: dict
    """
    pass

def evaluate_coding_accuracy() -> dict:
    """
    Evaluate the accuracy of the coding results against the gold standard.

    Computes both exact-match and hierarchical partial-credit scores using the
    scoring weights defined in data/gold_standard.json. For hierarchical scoring,
    a code that matches a parent category of the gold standard receives partial
    credit (e.g., G56.0 when G56.03 is correct scores 0.5).

    :return: A dictionary containing exact and hierarchical precision, recall, and F1 score.
    :rtype: dict
    """
    pass

def compare_reranker_prompts() -> dict:
    """
    Compare the coding accuracy of zero-shot, 1-shot, and 3-shot reranker prompts.

    Each prompt configuration should use the same retrieval results but differ only
    in the number of in-context examples provided to the LLM reranker. The examples
    (note-to-code pairs) for 1-shot and 3-shot must be invented by the implementer
    and must NOT be drawn from data/gold_standard.json.

    :return: A dictionary with keys 'zero_shot', 'one_shot', and 'three_shot',
             each containing precision, recall, and F1 score for that prompt configuration.
    :rtype: dict
    """
    pass


#### #! DO NOT MODIFY THIS CODE #! ####

def build_output() -> str:
    """
    Print the output of the script.
    """

    print("##### OUTPUT GENERATION #####")
    print()

    print("Test Output:")
    print()
    print(test_api())

    print()
    print("--------------------------------")
    print()

    print("1. Chart Schema:")
    print()
    print(get_chart_schema())

    print()
    print("--------------------------------")
    print()

    print("2. Chart to JSON:")
    print()
    print(transform_chart_to_json())

    print()
    print("--------------------------------")
    print()

    print("3. Upload Chart:")
    print()
    print(upload_chart())

    print()
    print("--------------------------------")
    print()

    print("4. List Charts:")
    print()
    print(list_charts())

    print()
    print("--------------------------------")
    print()

    print("5. Code Chart:")
    print()
    print(code_chart())

    print()
    print("--------------------------------")
    print()

    print("6. Coding Accuracy:")
    print()
    print(evaluate_coding_accuracy())

    print()
    print("--------------------------------")
    print()

    print("7. Reranker Prompt Comparison:")
    print()
    print(compare_reranker_prompts())

    print()
    print("--------------------------------")
    print()

    print("##### END OF OUTPUT GENERATION #####")

build_output()

#### #! END OF DO NOT MODIFY THIS CODE #! ####
