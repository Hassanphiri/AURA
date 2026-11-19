from app.brain.brain import AuraBrain


def main():

    print()
    print("=" * 60)
    print("                 AURA v0.1")
    print("        Autonomous Understanding &")
    print("             Robotic Assistant")
    print("=" * 60)
    print()

    try:
        aura = AuraBrain()
    except ValueError as error:
        print(f"ERROR: {error}")
        return

    print("AURA is online.")
    print("Type 'exit' to shut down.")
    print("Type 'memory' to inspect stored memories.")
    print("Type 'clear' to clear memory.")
    print()

    while True:

        try:
            user_input = input("You: ").strip()

        except KeyboardInterrupt:
            print("\nAURA shutting down.")
            break

        if not user_input:
            continue

        if user_input.lower() == "exit":
            print("AURA: Shutting down. Goodbye.")
            break

        if user_input.lower() == "memory":

            memories = aura.memory.get_all()

            if not memories:
                print("AURA: I have no stored memories.")
            else:
                print("\nAURA MEMORY")
                print("-" * 40)

                for memory in memories:
                    print(
                        f"[{memory['type']}] "
                        f"{memory['content']}"
                    )

                print()

            continue

        if user_input.lower() == "clear":

            aura.memory.clear()

            print(
                "AURA: Long-term memory has been cleared."
            )

            continue

        try:

            response = aura.chat(
                user_input
            )

            print()
            print(f"AURA: {response}")
            print()

        except Exception as error:

            print()
            print(
                f"AURA ERROR: {error}"
            )
            print()


if __name__ == "__main__":
    main()