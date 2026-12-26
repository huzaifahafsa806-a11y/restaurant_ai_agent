
from agent import agent

print("\nTesting Haveeli Order System...\n")

result = agent.run_sync(
    """
    I want to order one serving of Chicken Karahi (half).
    The menu item ID is M1.
    My delivery area is Saddar.

    Please calculate my order and show me:
    1. Item name
    2. Quantity
    3. Subtotal
    4. Delivery charges
    5. Grand total

    Do not save the order.
    """
)

print("\nAI RESPONSE:")
print(result.output)

print("\nTOOL CALLS:")
for message in result.all_messages():
    if hasattr(message, "parts"):
        for part in message.parts:
            if hasattr(part, "tool_name"):
                print("Tool:", part.tool_name)
                print("Arguments:", getattr(part, "args", None))
                print("Result:", getattr(part, "content", None))
