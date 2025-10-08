import requests

API_KEY = "fe8f0972-42af-448f-89d3-6d22fc5de307"  # Replace with your real API key
APPROVED_SENDER_ID = "KelvinTech"  # Your approved sender ID from SMSNotifyGH
DEFAULT_SENDER_ID = "SMSNotify"    # Fallback if custom sender is invalid


def start_menu():
    print("\n*** Welcome to SMS Sender ***")
    print("1. Send SMS")
    print("2. Check Balance")
    print("3. Exit App")

    try:
        choice = int(input("Provide option: "))
        if choice not in (1, 2, 3):
            raise ValueError
        return choice
    except ValueError:
        print("Invalid input! Please enter 1, 2, or 3.")
        return start_menu()


def sms_option():
    while True:
        option = start_menu()

        if option == 1:
            send_sms()
        elif option == 2:
            check_balance()
        elif option == 3:
            print("Exiting app... Goodbye!")
            break


def send_sms():
    content = input("Enter SMS content: ").strip()
    recipient = input("Enter recipient (e.g. +233XXXXXXXXX): ").strip()

    if not recipient.startswith("+233"):
        print("Invalid number! Must start with +233 for Ghana.")
        return

    sender_id = input(f"Enter sender ID (max 11 chars, no spaces) [default: {APPROVED_SENDER_ID}]: ").strip() or APPROVED_SENDER_ID
    sender_id = sender_id.replace(" ", "")[:11]  # remove any spaces and trim to 11 chars

    print(f"\nUsing sender ID: {sender_id}")

    try:
        response = requests.get(
            f"https://sms.smsnotifygh.com/smsapi?key={API_KEY}&to={recipient}&msg={content}&sender_id={sender_id}",
            timeout=10,
        )
        result = response.text
        print("\nServer response:", result)

        if '"invalid sender id' in result.lower():
            print("\n⚠️ Sender ID rejected by API. Retrying with default sender...")
            fallback_res = requests.get(
                f"https://sms.smsnotifygh.com/smsapi?key={API_KEY}&to={recipient}&msg={content}&sender_id={DEFAULT_SENDER_ID}",
                timeout=10,
            )
            print("Fallback response:", fallback_res.text)

    except requests.exceptions.ConnectTimeout:
        print("⏳ Connection timed out. Check your internet or API server.")
    except requests.exceptions.RequestException as e:
        print("❌ Failed to send SMS:", e)


def check_balance():
    try:
        response = requests.get(
            f"https://sms.smsnotifygh.com/api/smsapibalance?key={API_KEY}",
            timeout=10,
        )
        print("\nYour SMS balance:", response.text)
    except requests.exceptions.ConnectTimeout:
        print("⏳ Could not fetch balance. Connection timed out.")
    except requests.exceptions.RequestException as e:
        print("❌ Error checking balance:", e)


# Run the app
if __name__ == "__main__":
    sms_option()
