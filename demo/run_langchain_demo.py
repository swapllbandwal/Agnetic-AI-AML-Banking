"""
LangChain AML Demo
Demonstrates the LangChain-based AML investigation workflow
"""

import sys
from pathlib import Path

# Add project root to path
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

from src.workflow.langchain_aml_workflow import LangChainAMLWorkflow


def main():
    """Run LangChain AML investigation demo"""
    
    print("\n" + "="*80)
    print("LangChain-Based AML Investigation System")
    print("="*80 + "\n")
    
    # Initialize workflow
    print("Initializing LangChain workflow...")
    workflow = LangChainAMLWorkflow()
    print("✓ Workflow ready\n")
    
    # Run investigation
    alert_id = "ALRT0000"
    print(f"Starting investigation for Alert: {alert_id}\n")
    
    result = workflow.investigate_alert(alert_id)
    
    # Display results
    if result['success']:
        print("\n" + "="*80)
        print("📊 INVESTIGATION RESULTS")
        print("="*80)
        
        summary = result['investigation_summary']
        print("\nRisk Assessment:")
        print(f"  - Risk Score: {summary['risk_score']}/100")
        print(f"  - Risk Level: {summary['risk_level']}")
        print(f"  - SAR Filed: {'Yes' if summary['sar_filed'] else 'No'}")
        
        if summary['sar_filename']:
            print(f"  - SAR Report: {summary['sar_filename']}")
        
        print("\nExecution:")
        print(f"  - Duration: {summary['duration_seconds']} seconds")
        print(f"  - Completed: {summary['end_time']}")
        
        # Show agent metrics
        print("\n" + "-"*80)
        print("Agent Performance Metrics:")
        print("-"*80)
        
        metrics = workflow.get_agent_metrics()
        for agent_name, agent_metrics in metrics.items():
            print(f"\n{agent_name}:")
            print(f"  - Executions: {agent_metrics['execution_count']}")
            print(f"  - Avg Time: {agent_metrics['avg_time']:.2f}s")
        
        print("\n" + "="*80)
        print("Demo completed successfully!")
        print("="*80 + "\n")
    else:
        print(f"\nInvestigation failed: {result.get('error', 'Unknown error')}\n")


if __name__ == "__main__":
    main()
