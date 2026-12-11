from groq import generate_response

def score_prompt(prompt):
    evaluation_prompt = f"""
    Evaluate this prompt on a scale of 100.

    Prompt: {prompt}

    Scoring criteria:
    - Clarity: 25 points
    - Specificity: 25 points
    - Context: 20 points
    - Constraints: 15 points
    - Output format: 15 points

    Return:
    - Individual category scores
    - Total score
    - Strengths
    - Weaknesses
    - Suggestions for improvement
    """

    return generate_response(evaluation_prompt)

def prompt_engineering_activity():
    print("Welcome to the AI Prompt Engineering Tutorial!")

    vague = input("Enter a vague prompt: ")
    print("\nAI's response to vague prompt:")
    print(generate_response(vague))

    specific = input("\nNow, make it more specific: ")
    print("\nAI's response to specific prompt:")
    print(generate_response(specific))

    context = input("\nNow, add context to your specific prompt: ")
    print("\nAI's response to contextual prompt:")
    print(generate_response(context))

    vague_prompt_score = score_prompt(vague)
    specific_prompt_score = score_prompt(specific)
    context_prompt_score = score_prompt(context)

    yn_scoring = input("Do you want to see the scores of the prompts? (yes or no): ").strip()

    if yn_scoring and yn_scoring.lower() in ["yes", "y"]:
        print(f"\n{vague_prompt_score}\n{specific_prompt_score}\n{context_prompt_score}")

if __name__ == "__main__":
    prompt_engineering_activity()
