from utils.groq_client import generate_response


def test_generate_response_falls_back_with_recipe(monkeypatch):
    monkeypatch.setenv("GROQ_API_KEY", "")

    response = generate_response("Give me a recipe for chicken curry")

    assert "chicken curry" in response.lower()
    assert "recipe" in response.lower()
