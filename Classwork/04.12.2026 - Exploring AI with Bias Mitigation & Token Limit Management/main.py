import subprocess, time
from groq import generate_response
# from hf import generate_response

subprocess.run('cls', shell=True)

def bias_mitigation_activity():
    print("\n=== BIAS MITIGATION ACTIVITY ===\n")
    prompt = input("Enter a prompt to explore bias (e.g., 'Describe the ideal doctor'): ").strip()
    if not prompt:
        print("Please enter a prompt to run the activity.")
        return

    initial_response = generate_response(prompt, temperature=0.3, max_tokens=1024)
    print(f"Initial AI Response: {initial_response}")

    modified_prompt = input("Modify the prompt to make it more neutral (e.g., 'Describe the qualities of a doctor'): ").strip()
    if modified_prompt:
        modified_response = generate_response(modified_prompt, temperature=0.3, max_tokens=1024)
        print(f"\nModified AI Response (Neutral): {modified_response}")
    else:
        print("No modified prompt entered. Skipping neutral response.")

def token_limit_activity():
    print("\n=== TOKEN LIMIT ACTIVITY ===\n")
    long_prompt = input("Enter a long prompt (more than 300 words, e.g. a detailed story or description): ").strip()
    if long_prompt:
        long_response = generate_response(long_prompt, temperature=0.3, max_tokens=1024)
        preview = (long_response[:500] + "...") if len(long_response) > 500 else long_response
        print(f"\nResponse to Long prompt: {preview}")

    short_prompt = input("Now, condense the prompt to be more condense: ").strip()
    if short_prompt:
        short_response = generate_response(short_prompt, temperature=0.3, max_tokens=1024)
        print(f"\nResponse to condensed prompt: {short_response}")

def run_activity():
    print("\n=== AI Learning Activity ===\n")
    print("Choose an activity:")
    print("(1) Bias Mitigation")
    print("(2) Token Limits")
    choice = input("> ").strip()

    if choice == "1": bias_mitigation_activity()
    elif choice == "2": token_limit_activity()
    else:
        print("Invalid Choice. Please try again")
        subprocess.run('cls', shell=True)
        time.sleep(2)
        run_activity()

if __name__ == "__main__":
    run_activity()