import json
from ChatbotWebsite.utils.alert_utils import send_sms_alert, send_whatsapp_alert
from flask_login import current_user

# Load tests from json file
with open("ChatbotWebsite/static/data/tests.json") as file:
    tests = json.load(file)


# Get test questions
def get_questions(title):
    for test in tests["tests"]:
        if test["title"] == title:
            return test["questions"]
    return "Test not found"


# Get test score message and trigger alert if needed
def get_test_messages(title, score, user=None):
    score = int(score)
    message = ""
    severity = ""

    if title.lower() == "depression test":
        if score > 20:
            severity = "high"
            message = "Depression Test: Severe Depression"
        elif score > 15:
            severity = "moderate"
            message = "Depression Test: Moderately Severe Depression"
        elif score > 10:
            severity = "moderate"
            message = "Depression Test: Moderate Depression"
        elif score > 5:
            severity = "low"
            message = "Depression Test: Mild Depression"
        else:
            severity = "none"
            message = "Depression Test: No Depression"
        message += (
            f" - Score: {score}/27 (Your responses indicate that you may be at risk of harming yourself. If you need immediate help, click the SOS button on top right!)"
        )

    elif title.lower() == "anxiety test":
        if score > 15:
            severity = "high"
            message = "Anxiety Test: Severe Anxiety"
        elif score > 10:
            severity = "moderate"
            message = "Anxiety Test: Moderate Anxiety"
        elif score > 5:
            severity = "low"
            message = "Anxiety Test: Mild Anxiety"
        else:
            severity = "none"
            message = "Anxiety Test: No Anxiety"
        message += f" - Score: {score}/21"

    else:
        severity = "unknown"
        message = "Test Title not found"

    message += ". These results are not meant to be a diagnosis. You can meet with a doctor or therapist to get a diagnosis and/or access therapy or medications. Sharing these results with someone you trust can be a great place to start."

    # Send alert if severity is high
    if severity == "high" and user:
        alert_message = f"Urgent: {user.username} has shown signs of high {title.lower()}. Please reach out."
        send_sms_alert(user.trusted_contact_phone, alert_message)
        send_whatsapp_alert(user.trusted_contact_whatsapp, alert_message)

    return message
