from flask import url_for, current_app
from flask_mail import Message
import secrets
import os
from PIL import Image
from ChatbotWebsite import mail
from ChatbotWebsite.models import Psychologist


# function to save the user profile picture
def save_picture(form_picture):
    random_hex = secrets.token_hex(8)
    _, f_ext = os.path.splitext(form_picture.filename)
    picture_fn = random_hex + f_ext
    picture_path = os.path.join(
        current_app.root_path, "static/profile_images", picture_fn
    )
    output_size = (190, 190)
    image = Image.open(form_picture).convert("RGB")
    image.thumbnail(output_size)
    image.save(picture_path)

    return picture_fn


# function to send the reset password email
def send_reset_email(user):
    token = user.get_reset_token()
    msg = Message(
        "Password Reset Request", sender="noreply@chatbot.com", recipients=[user.email]
    )
    msg.body = f"""To reset your password, visit the following link:
{url_for('users.reset_token', token=token, _external=True)}
Please do not reply to this email and share this email with anyone.
    
If you did not make this request then simply ignore this email and no changes will be made.
"""
    mail.send(msg)


def send_alert_email(user, issue, severity):
    if user.emergency_contact_email:
        msg = Message(
            subject=f"[URGENT] {user.username} may need support 💬",
            sender="noreply@mentalhealthbot.com",
            recipients=[user.emergency_contact_email],
        )
        msg.body = f"""
Hello {user.emergency_contact_name or "Family Member"},

This is an automated alert from the Mental Health Chatbot platform.

We detected that {user.username} recently completed a mental health test related to {issue} and the severity level was marked as **{severity.upper()}**.

This may be a sign that they are going through a difficult time.

Please consider reaching out and offering your support.

Note: This alert was generated automatically because {user.username} had listed you as a trusted contact.

- Mental Health Chatbot Team
        """
        mail.send(msg)

def recommend_psychologist(severity, test_type):
    issue = "depression"
    if "anxiety" in test_type.lower():
        issue = "anxiety"
    elif "stress" in test_type.lower():
        issue = "stress"

    recommendations = Psychologist.query.filter_by(
        specialization=issue,
        severity_level=severity
    ).all()

    return recommendations