# Policy Answer Checker

A Python-based semantic policy claim checker that verifies AI-generated answers against a reference policy document.

The application breaks an AI-generated answer into individual claims and checks each claim against the reference document using an LLM.

## Features

- Splits AI-generated answers into individual claims.
- Verifies claims using the reference policy.
- Identifies supported, unsupported, and uncertain claims.
- Provides supporting evidence and an explanation for each verdict.
- Includes automated test cases.

## Technology Stack

- Python
- Groq API
- OpenAI Python SDK
- Python unittest

## Project Structure

```text
policy-answer-checker/
├── checker.py
├── test_checker.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## Installation

Clone the repository:

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd policy-answer-checker
```

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

## Configuration

Create a `.env` file in the project directory.

Add your Groq API key and model:

```text
GROQ_API_KEY=your_groq_api_key
GROQ_MODEL=openai/gpt-oss-120b
```

Get your API key from https://console.groq.com/keys.

Never commit your `.env` file to GitHub.

## Run the Application

```bash
python checker.py
```

Enter the reference policy and AI-generated answer when prompted.

## Run Tests

```bash
python -m unittest -v
```

## Verdicts

- **Supported:** The reference policy supports the claim.
- **Unsupported:** The claim is not supported by the reference policy.
- **Uncertain:** The claim is only partially supported or the evidence is insufficient.

## Limitations

The checker relies on LLM-based verification. Its results may occasionally be incorrect. Numerical differences, negations, and unsupported assumptions should be carefully evaluated. Human review is recommended for important policy decisions.

## Future Improvements

- Add semantic search using embeddings.
- Support PDF and DOCX policy documents.
- Improve evidence verification.
- Add a web interface using FastAPI.
- Add more automated tests, including API-mocked tests.