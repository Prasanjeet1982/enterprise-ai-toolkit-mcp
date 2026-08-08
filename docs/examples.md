# Examples & Use Cases

## 1. RAG Research Example Call

```json
{
  "jsonrpc": "2.0",
  "id": 1,
  "method": "tools/call",
  "params": {
    "name": "generate_rag_answer",
    "arguments": {
      "question": "What is the mandatory encryption standard for data at rest?",
      "top_k": 3
    }
  }
}
```

## 2. Natural Language SQL Generation Call

```json
{
  "jsonrpc": "2.0",
  "id": 2,
  "method": "tools/call",
  "params": {
    "name": "generate_sql",
    "arguments": {
      "question": "Which top 5 customers have the highest risk segment?"
    }
  }
}
```

## 3. AI Architecture Design Call

```json
{
  "jsonrpc": "2.0",
  "id": 3,
  "method": "tools/call",
  "params": {
    "name": "design_ai_architecture",
    "arguments": {
      "business_problem": "Automated Insurance Claim Verification System",
      "expected_volume": "100000 documents/month",
      "cloud": "GCP"
    }
  }
}
```
