from app.llm_client import analyze_ticket
import uuid
from datetime import datetime

def generate_output(ticket, result):
    ticket_id = uuid.uuid4()
    output = {
        "ticket_id": str(ticket_id),
        "original_customer_message": ticket,
        "ai_analysis":{
            "category": result.category,
            "priority": result.priority,
            "sentiment": result.sentiment,
            "summary": result.summary,
            "suggested_response": result.suggested_response,
            "requires_human_review": result.requires_human_review,
            "confidence": result.confidence
        },
        "timestamp": datetime.now().isoformat(),
        "human_review_flag": result.requires_human_review
    }
    return output



def main():

    print("\nAI SUPPORT TICKET COPILOT")
    print("-" * 40)

    ticket = input(
        "\nEnter customer support ticket:\n"
    )

    try:

        result = analyze_ticket(ticket)

        print("\nTICKET ANALYSIS")
        print("-" * 40)
        output = generate_output(ticket, result)
        filename = f"tickets/{output['ticket_id']}.json"
        print("\nSAVING ANALYSIS TO FILE...")
        print("-" * 40)
        with open(filename, "w") as f:
            import json
            json.dump(output, f, indent=4)

        print("\nANALYSIS SAVED SUCCESSFULLY TO FILE:", filename)
        print("-" * 40)
        print("Category:", result.category)
        print("Priority:", result.priority)
        print("Sentiment:", result.sentiment)

        print("\nSummary:")
        print(result.summary)

        print("\nSuggested Response:")
        print(result.suggested_response)

        print(
            "\nHuman Review Required:",
            result.requires_human_review
        )
        print("\nConfidence:", result.confidence)

    except Exception as error:
        print("\nApplication Error:", error)


if __name__ == "__main__":
    main()