# Document Search API

A minimal REST API using FastAPI and PostgreSQL for cosine similarity search on document embeddings.

## Features
- Endpoint: `/documents/search?query=your_text`
- Mocked embeddings and cosine similarity scoring
- Basic validation, error handling, and audit logging to `audit.log`

## Run
```bash
pip install -r requirements.txt
uvicorn app:app --reload
```

## Future Work
To comply with GDPR, expand the audit log to include:
- User identifiers (hashed)
- Consent tracking for data access
- Automated log retention and deletion policies
