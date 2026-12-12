from rag_agent import ClinicAssistant, remember, MEMORY

MEMORY.unlink(missing_ok=True)
remember("kofi", "language", "Twi")
remember("ama", "language", "English")

for field, value in [("diagnosis", "diabetes"), ("nhis_number", "12345678")]:
    try:
        remember("kofi", field, value)
    except ValueError as err:
        print("Refused:", err)

print("\nmemory.json:", MEMORY.read_text())
for user in ["kofi", "ama"]:
    bot = ClinicAssistant(user=user)
    print(f"\n[{user}] loaded preferences: {bot.prefs}")
    print("A:", bot.ask("When is the child welfare clinic held?")["answer"])