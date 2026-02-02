from agent import set_mode, get_current_mode, current_graph
import agent
from modes import list_modes, get_mode
from voice import speak


def select_mode():
    """Display mode selection menu."""
    print("\n📋 Select a Mode:")
    print("-" * 30)
    modes = list_modes()
    for i, (key, name) in enumerate(modes, 1):
        print(f"  {i}. {name}")
    print("-" * 30)
    
    while True:
        choice = input(f"Enter choice (1-{len(modes)}): ").strip()
        if choice == "1":
            return "default"
        elif choice == "2":
            return "companion"
        elif choice == "3":
            return "roaster"
        else:
            print("Invalid choice. Try again.")


def run_agent():
    # Mode selection at startup
    mode = select_mode()
    set_mode(mode)
    mode_config = get_mode(mode)
    
    # Voice is enabled only in companion mode
    voice_enabled = (mode == "companion")
    
    print(f"\n🤖 {mode_config['name']} Mode Active")
    if voice_enabled:
        print("🎙️ Voice enabled!")
    print("Type 'quit' to exit | 'switch' to change mode | 'voice' to toggle voice\n")
    
    # Thread ID for conversation memory
    config = {"configurable": {"thread_id": f"session_{mode}"}}
    
    while True:
        user_input = input("You: ").strip()
        
        if not user_input:
            continue
        if user_input.lower() in ['quit', 'exit', 'q']:
            if voice_enabled:
                speak("Goodbye! Talk to you soon!")
            print("\nGoodbye! 👋")
            break
        if user_input.lower() == 'switch':
            mode = select_mode()
            set_mode(mode)
            mode_config = get_mode(mode)
            config = {"configurable": {"thread_id": f"session_{mode}"}}
            voice_enabled = (mode == "companion")
            print(f"\n🔄 Switched to {mode_config['name']} Mode")
            if voice_enabled:
                print("🎙️ Voice enabled!")
            print()
            continue
        if user_input.lower() == 'voice':
            voice_enabled = not voice_enabled
            status = "enabled 🎙️" if voice_enabled else "disabled 🔇"
            print(f"\nVoice {status}\n")
            continue
        
        print()
        events = agent.current_graph.stream(
            {"messages": [("user", user_input)]},
            config=config,
            stream_mode="values"
        )
        
        # Collect the final response
        final_response = None
        for event in events:
            msg = event["messages"][-1]
            msg.pretty_print()
            final_response = msg
        
        # Speak the response if voice is enabled (companion mode)
        if voice_enabled and final_response and hasattr(final_response, 'content'):
            speak(final_response.content)
        
        print()


if __name__ == "__main__":
    run_agent()