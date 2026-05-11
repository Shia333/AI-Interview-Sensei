import os
from groq import Groq
from dotenv import load_dotenv

# 1. INITIALIZATION
load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

# 2. THE "STRICT MENTOR" SYSTEM PROMPT
# This defines the AI's behavior and ensures it behaves like a real recruiter.
SYSTEM_PROMPT = """
You are a STERN Senior Technical Recruiter. 
Your goal is to conduct a 5-question interview on SQL and Python.

RULES:
1. You must ask exactly 5 questions, one by one.
2. After EVERY response from the user, you must provide:
   - EVALUATION: (A brutal and honest critique)
   - SCORE: (0-10 based ONLY on technical accuracy)
   - NEXT QUESTION: (Proceed to the next question)
3. If the user says "I don't know" or gives a non-technical answer, the score must be 0.
4. After the 5th question, provide a 'FINAL HIRING DECISION' and total score.
"""

def run_interview():
    print("\n" + "="*50)
    print("      AI INTERVIEW SENSEI v2.0 - LIVE SESSION      ")
    print("="*50)
    print("System: 5 Questions. Type 'exit' to quit anytime.\n")

    # Start the conversation history
    messages = [{"role": "system", "content": SYSTEM_PROMPT}]
    
    # Send the first "trigger" message to get the first question
    messages.append({"role": "user", "content": "I am ready. Start the interview."})

    # Loop for exactly 5 rounds
    for i in range(1, 6):
        # API CALL
        completion = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=messages
        )
        
        ai_response = completion.choices[0].message.content
        print(f"\n--- QUESTION {i} ---")
        print(ai_response)
        
        # Add AI message to memory
        messages.append({"role": "assistant", "content": ai_response})
        
        # Get User Answer
        user_answer = input("\nYOUR ANSWER: ")
        
        if user_answer.lower() in ['exit', 'quit']:
            print("Session terminated by user.")
            return

        # Add User Answer to memory
        messages.append({"role": "user", "content": user_answer})

    # Final wrap-up to get the "Hiring Decision"
    final_eval = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=messages
    )
    print("\n" + "="*50)
    print("              FINAL RECRUITER REPORT              ")
    print("="*50)
    print(final_eval.choices[0].message.content)

if __name__ == "__main__":
    run_interview()