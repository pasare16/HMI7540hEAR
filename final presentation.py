def ask_yes_no(question):
    while True:
        answer = input(question + " (yes/no): ").strip().lower()
        if answer in ["yes", "y"]:
            return True
        elif answer in ["no", "n"]:
            return False
        else:
            print("Please answer 'yes' or 'no'.")


def ask_duration():
    print("\nHow long have symptoms been present?")
    print("1. Less than 48 hours")
    print("2. 2 days to 2 weeks")
    print("3. More than 2 weeks")
    while True:
        choice = input("Enter 1, 2, or 3: ").strip()
        if choice in ["1", "2", "3"]:
            return int(choice)
        print("Invalid choice.")


def hearing_test_decision():
    print("=== ENT Otology Scheduling Guide ===\n")
    print("Welcome to the ENT scheduling assistant. This guide helps determine the right appointment type based on your symptoms.\n")


    # Patient info
    name = input("Enter patient name: ").strip()
    age = input("Enter patient age: ").strip()


    print(f"\nPatient: {name}, Age: {age}\n")


    hearing_loss = ask_yes_no("Does the patient report hearing loss?")
    sudden_loss = False
    if hearing_loss:
        sudden_loss = ask_yes_no("Was the hearing loss sudden?")
    tinnitus = ask_yes_no("Does the patient have tinnitus (ringing in ears)?")
    vertigo = ask_yes_no("Does the patient have vertigo or dizziness?")
    ear_pain = ask_yes_no("Does the patient have ear pain?")
    ear_discharge = ask_yes_no("Is there ear discharge?")
    fullness = ask_yes_no("Does the patient feel ear fullness or pressure?")
    wax_history = ask_yes_no("History of earwax blockage?")
    duration = ask_duration()


    duration_texts = {1: "Less than 48 hours", 2: "2 days to 2 weeks", 3: "More than 2 weeks"}
    duration_text = duration_texts[duration]


    # Collect selected symptoms
    selected_symptoms = []
    if hearing_loss:
        selected_symptoms.append("Hearing loss")
        if sudden_loss:
            selected_symptoms.append("Sudden hearing loss")
    if tinnitus:
        selected_symptoms.append("Tinnitus")
    if vertigo:
        selected_symptoms.append("Vertigo")
    if ear_pain:
        selected_symptoms.append("Ear pain")
    if ear_discharge:
        selected_symptoms.append("Ear discharge")
    if fullness:
        selected_symptoms.append("Ear fullness/pressure")
    if wax_history:
        selected_symptoms.append("History of earwax blockage")


    recommendation = ""


    # Core decision logic
    if sudden_loss:
        recommendation += "⚠️ URGENT: Sudden hearing loss detected.\n→ Same-day ENT evaluation AND hearing test required.\n"


    elif hearing_loss:
        recommendation += "→ Schedule hearing test (audiogram) with audiology.\n"
        if duration == 1:
            recommendation += "→ Consider ENT review if persists beyond 48 hours.\n"
        else:
            recommendation += "→ ENT + audiology appointment recommended.\n"


    elif tinnitus or fullness:
        recommendation += "→ Hearing test recommended (possible inner/middle ear issue).\n"
        if vertigo:
            recommendation += "→ Add vestibular/ENT evaluation.\n"


    elif vertigo:
        recommendation += "→ ENT evaluation recommended.\n→ Hearing test may be added depending on findings.\n"


    elif ear_pain or ear_discharge:
        recommendation += "→ ENT evaluation first (possible infection).\n→ Hearing test after medical treatment if needed.\n"


    elif wax_history:
        recommendation += "→ Schedule ear cleaning.\n→ Hearing test only if symptoms persist after removal.\n"


    else:
        recommendation += "→ No immediate hearing test required.\n→ Routine ENT visit if symptoms change or persist.\n"


    print("\n--- Recommendation ---\n")
    print(recommendation)


    # Explanation of recommendation
    print("\n--- Explanation of Recommendation ---")
    print("The recommendation is based on clinical guidelines for ear and hearing disorders:")
    print()
    print("• Patients with ear wax, wax history, or ear discharge need to have their ears cleaned first before a hearing test.")
    print("  Reason: Wax or discharge can block sound conduction and cause false hearing loss results. Cleaning ensures accurate testing.")
    print()
    print("• Patients with tinnitus, vertigo, hearing loss, or sudden hearing loss require a hearing test unless there is wax or discharge.")
    print("  Reason: These symptoms often indicate inner ear or auditory nerve issues that need immediate evaluation. Wax/discharge must be ruled out first.")
    print()
    print("This approach prioritizes accurate diagnosis and appropriate treatment sequencing.")


    print("\n--- Final Summary ---")
    print(f"Name: {name}")
    print(f"Age: {age}")
    print(f"Duration: {duration_text}")
    if selected_symptoms:
        print(f"Selected Symptoms: {', '.join(selected_symptoms)}")
    else:
        print("Selected Symptoms: None")
    print(f"Recommendation: {recommendation.strip()}")


# Run the tool
if __name__ == "__main__":
    hearing_test_decision()
