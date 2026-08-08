"""
BASIC AI AGENT
================
Ye ek chhota lekin REAL agent hai. Isme:
1. Hum Claude ko ek task dete hain
2. Claude decide karta hai ki tool use karna hai ya seedha jawab dena hai
3. Agar tool chahiye, to hum use run karke result Claude ko wapas dete hain
4. Ye loop tab tak chalta hai jab tak Claude final answer na de de

Run karne se pehle: pip install anthropic
Aur apni API key environment variable mein set karo:
  export ANTHROPIC_API_KEY="your-key-here"
"""

import anthropic
from tools import AVAILABLE_TOOLS, TOOL_SCHEMAS

client = anthropic.Anthropic()  # ye ANTHROPIC_API_KEY env variable se key uthata hai

MODEL = "claude-sonnet-4-5"  # aap chahe to koi bhi available model use kar sakte hain


def run_agent(user_task: str, max_steps: int = 6):
    """Agent loop: LLM se baat karta hai, tools chalata hai, jab tak final jawab na mile."""

    messages = [{"role": "user", "content": user_task}]
    print(f"\n🧑 User: {user_task}\n")

    for step in range(max_steps):
        response = client.messages.create(
            model=MODEL,
            max_tokens=1024,
            tools=TOOL_SCHEMAS,
            messages=messages,
        )

        # Claude ka response messages history mein add karo
        messages.append({"role": "assistant", "content": response.content})

        # Check karo Claude ne tool use karna chaha ya nahi
        if response.stop_reason == "tool_use":
            tool_results = []

            for block in response.content:
                if block.type == "text" and block.text.strip():
                    print(f"🤖 Claude (soch raha hai): {block.text}\n")

                if block.type == "tool_use":
                    tool_name = block.name
                    tool_input = block.input
                    print(f"🔧 Tool call: {tool_name}({tool_input})")

                    # actual Python function chalao
                    tool_function = AVAILABLE_TOOLS[tool_name]
                    result = tool_function(**tool_input)
                    print(f"   -> Result: {result}\n")

                    tool_results.append(
                        {
                            "type": "tool_result",
                            "tool_use_id": block.id,
                            "content": str(result),
                        }
                    )

            # tool ka result wapas Claude ko bhejo, taaki wo aage soch sake
            messages.append({"role": "user", "content": tool_results})

        else:
            # Claude ne final answer de diya
            final_text = "".join(
                block.text for block in response.content if block.type == "text"
            )
            print(f"✅ Final Answer: {final_text}\n")
            return final_text

    print("⚠️ Max steps reach ho gaye, agent ruk gaya.")
    return None


if __name__ == "__main__":
    # Ye kuch example tasks hain jo tum try kar sakte ho.
    # Har task alag tool(s) use karega.

    run_agent("15 ka square root nikaalo aur batao abhi kitna time hua hai")

    # run_agent("Is sentence mein kitne words hain: 'AI agents are the future of software'")
    # run_agent("(45 * 12) - 100 kitna hota hai?")
