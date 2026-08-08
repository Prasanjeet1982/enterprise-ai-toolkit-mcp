export const DEFAULT_TOOL_INPUTS: Record<string, Record<string, any>> = {
  extract_document: {
    text_content: "Enterprise BFSI Regulatory Standard 2026:\nSection 1: Data retention requires 7 years storage for credit accounts.\nSection 2: AES-256 GCM encryption at rest.",
    filename: "regulatory_compliance.txt"
  },
  summarize_document: {
    text_content: "Quarterly Revenue Report: Net income increased by $14.2M (+18.4% YoY). Operating margin expanded by 240 bps to 32.1%. Cloud transition costs decreased by 12%.",
    detail_level: "medium"
  },
  analyze_contract: {
    contract_text: "Master Agreement between Acme Financial ($250,000 USD/year) and CloudScale Inc. Term: 24 months with 60-day auto-renewal notice deadline."
  },
  search_knowledge: {
    query: "AES-256 data retention policy",
    top_k: 3
  },
  generate_rag_answer: {
    question: "What is the mandatory encryption standard for data at rest?",
    top_k: 3
  },
  query_knowledge_graph: {
    entity_id: "e-c1",
    max_depth: 2
  },
  generate_sql: {
    question: "What were the top 10 customers by total account balance?"
  },
  validate_sql: {
    sql: "SELECT customer_id, first_name, email FROM customers WHERE risk_segment = 'LOW' LIMIT 10;"
  },
  execute_sql: {
    sql: "SELECT c.customer_id, c.first_name, c.email, a.account_type, a.balance FROM customers c JOIN accounts a ON c.customer_id = a.customer_id ORDER BY a.balance DESC LIMIT 5;"
  },
  analyze_database_schema: {},
  evaluate_llm: {
    input_prompt: "What are the key security requirements for cloud RAG?",
    output_text: "Cloud RAG requirements include AES-256 encryption, prompt injection protection, and audit logging."
  },
  estimate_llm_cost: {
    model: "gemini-2.5-flash",
    input_tokens: 50000,
    output_tokens: 10000,
    requests_per_day: 5000
  },
  analyze_prompt: {
    prompt: "Summarize quarterly compliance updates and check data retention periods."
  },
  recommend_llm: {
    use_case: "Enterprise Contract Risk Screening",
    budget_level: "medium",
    max_latency_ms: 2000
  },
  design_ai_architecture: {
    business_problem: "Automated Insurance Claim Verification System",
    expected_volume: "50000 documents/month",
    cloud: "GCP"
  },
  estimate_ai_solution_cost: {
    monthly_documents: 50000,
    avg_pages_per_doc: 5,
    user_queries_per_day: 10000
  }
};
