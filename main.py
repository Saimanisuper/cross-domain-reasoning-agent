import os
import sys

# Ensure src is in path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), 'src')))

from mcp_server import MCPServer
from agents.moderator import ModeratorAgent
from knowledge_base import DEBATES

def main():
    mcp = MCPServer()
    moderator = ModeratorAgent(mcp)
    
    # Clear screen for premium feel
    os.system('cls' if os.name == 'nt' else 'clear')
    
    print("======================================================================")
    print("              CROSS-DOMAIN REASONING AGENT (SCRIPTED)               ")
    print("======================================================================")
    print("\nSelect a high-stakes industry question to begin the reasoning process:\n")
    
    questions = list(DEBATES.keys())
    for i, q in enumerate(questions, 1):
        print(f"[{i}] {q}")
    
    print("\n[0] Exit")
    
    try:
        choice = int(input("\nEnter choice index: "))
        if choice == 0:
            print("Exiting...")
            return
        
        if 1 <= choice <= len(questions):
            selected_q = questions[choice-1]
            moderator.run_process(selected_q)
        else:
            print("Invalid choice.")
            
    except ValueError:
        print("Please enter a valid number.")

if __name__ == "__main__":
    main()
