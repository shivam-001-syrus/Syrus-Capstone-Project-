import os
from pydantic import BaseModel


class ExpenseInput(BaseModel):
    item_name: str
    amount: float
    category: str
    vendor: str

class AuditResult(BaseModel):
    item_name: str
    amount: float
    is_compliant: bool
    alert_level: str
    reasoning: str


def parse_expense_node(data: dict) -> ExpenseInput:
    print("\n[Node 1: ParseExpenseNode] Ingesting raw input data...")
    return ExpenseInput(**data)

def audit_policy_node(expense: ExpenseInput) -> AuditResult:
    print("[Node 2: AuditPolicyNode] Evaluating expense constraints dynamically...")
    is_compliant = True
    alert_level = "LOW"
    reasoning = "Expense is fully within budget limits and category guidelines."
    
    # Core logic rules
    if expense.amount > 100.0:
        is_compliant = False
        alert_level = "CRITICAL"
        reasoning = f"Amount (${expense.amount}) violates the strict $100 micro-budget ceiling."
    elif expense.category.lower() == "entertainment":
        is_compliant = False
        alert_level = "MEDIUM"
        reasoning = "Specialized 'Entertainment' categories require executive pre-clearance strings."
        
    return AuditResult(
        item_name=expense.item_name,
        amount=expense.amount,
        is_compliant=is_compliant,
        alert_level=alert_level,
        reasoning=reasoning
    )

def triage_approval_node(audit: AuditResult):
    print("[Node 3: TriageApprovalNode] Launching Human-in-the-Loop Triage Checkpoint...")
    print(f"\n==========================================")
    print(f"           NANO-SPEND AUDIT REPORT        ")
    print(f"==========================================")
    print(f" Target Item   : {audit.item_name}")
    print(f" Total Amount  : ${audit.amount}")
    print(f" Policy Status : {'COMPLIANT' if audit.is_compliant else 'NON-COMPLIANT'}")
    print(f" Risk Severity : {audit.alert_level}")
    print(f" Diagnostics   : {audit.reasoning}")
    print(f"==========================================")
    
    
    user_action = input("\n[ACTION REQUIRED] Type 'APPROVE' to commit or 'REJECT' to flag: ").strip().upper()
    if user_action == "APPROVE":
        print("\n[SUCCESS] Transaction approved and committed safely to the ledger database.")
    else:
        print("\n[FLAGGED] Transaction rejected. Dispatched warning packet to administration logs.")

if __name__ == "__main__":
    
    sample_payload = {
        "item_name": "Client Strategy Dinner",
        "amount": 145.20,
        "category": "Entertainment",
        "vendor": "The Blue Bistro"
    }
    
    print("Executing Graph Workflow Workflow: START -> Parse -> Audit -> Triage -> END")
    parsed_data = parse_expense_node(sample_payload)
    final_report = audit_policy_node(parsed_data)
    triage_approval_node(final_report)
    print("\nWorkflow runtime lifecycle closed cleanly.")