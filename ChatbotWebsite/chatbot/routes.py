from flask import Blueprint, render_template, request, jsonify, url_for, flash, redirect
'''from flask_login import current_user'''
from flask_login import current_user, login_required

from ChatbotWebsite import db
from ChatbotWebsite.chatbot.chatbot import *
from ChatbotWebsite.chatbot.topic import *
from ChatbotWebsite.chatbot.test import *
from ChatbotWebsite.chatbot.mindfulness import *
from ChatbotWebsite.models import ChatMessage
from ChatbotWebsite.users.utils import send_alert_email
from ChatbotWebsite.models import UserTestHistory, Psychologist
from ChatbotWebsite.users.utils import send_alert_email, recommend_psychologist
from ChatbotWebsite.utils.alert_utils import send_sms_alert, send_whatsapp_alert


chatbot = Blueprint("chatbot", __name__)


# Chat Page (Main Page)
@chatbot.route("/chat")
def chat():
    messages = None
    if current_user.is_authenticated:
        messages = ChatMessage.query.filter_by(user_id=current_user.id).all()
    return render_template(
        "chat/chat.html",
        title="Chat",
        topics=topics,
        messages=messages,
        tests=tests,
        mindfulness_exercises=mindfulness_exercises,
    )


# Chat Messages, Post reqeust, get response from chatbot and add both messages to database
@chatbot.route("/chat_messages", methods=["POST"])
def chatting():
    message = request.form["msg"]
    response = get_response(message)
    if current_user.is_authenticated:
        user_message = ChatMessage(sender="user", message=message, user=current_user)
        bot_message = ChatMessage(sender="bot", message=response, user=current_user)
        db.session.add(user_message)
        db.session.add(bot_message)
        db.session.commit()
    return jsonify({"msg": response})


# Topic, Post request, get contents from topic and add all messages to database
@chatbot.route("/topic", methods=["POST"])
def topic():
    title = request.form["title"]
    contents = get_content(title)
    if current_user.is_authenticated:
        user_message = ChatMessage(sender="user", message=title, user=current_user)
        db.session.add(user_message)
        for content in contents:
            bot_message = ChatMessage(sender="bot", message=content, user=current_user)
            db.session.add(bot_message)
        db.session.commit()
    return jsonify({"contents": contents})


# Test, Post request, get questions from test
@chatbot.route("/test", methods=["POST"])
def test():
    title = request.form["title"]
    questions = get_questions(title)
    if current_user.is_authenticated:
        user_message = ChatMessage(sender="user", message=title, user=current_user)
        db.session.add(user_message)
        db.session.commit()
    return jsonify({"questions": questions})


# Test Score, Post request, get score message from test and add result to database

@chatbot.route("/score", methods=["POST"])
def score():
    score = int(request.form["score"])
    title = request.form["title"]

    score_message = get_test_messages(title, score)

    severity = "mild"
    if title == "Depression Test":
        if score >= 20:
            severity = "severe"
        elif score >= 10:
            severity = "moderate"
    elif title == "Anxiety Test":
        if score >= 15:
            severity = "severe"
        elif score >= 8:
            severity = "moderate"

    if current_user.is_authenticated:
        # Save test history
        history = UserTestHistory(user_id=current_user.id, test_type=title, severity=severity)
        db.session.add(history)

        # Send email alert if severity is severe
        if severity == "severe":
            send_alert_email(current_user, title, severity)
            flash("An alert was sent to your trusted contact for support.", "info")
            # ✅ Send SMS and WhatsApp alerts
    try:
        trusted_number = current_user.trusted_contact_phone # Make sure this field exists in your User model
        trusted_whatsapp= current_user.trusted_contact_whatsapp # Make sure this field exists in your User model
        alert_msg = f"🚨 ALERT: {current_user.username} may be experiencing severe {title.lower()}. Please reach out and check on them."
        
        send_sms_alert(trusted_number, alert_msg)
        send_whatsapp_alert(trusted_whatsapp, alert_msg)

        flash("Email,SMS and WhatsApp alert sent to trusted contact.", "info")
    except Exception as e:
        print("⚠️ Failed to send SMS/WhatsApp:", e)
        flash("Failed to send SMS/WhatsApp alert.", "danger")

        # Store response in chat
        bot_score_message = ChatMessage(sender="bot", message=score_message, user=current_user)
        db.session.add(bot_score_message)

        db.session.commit()

    # Fetch recommended psychologists
    recommendations = recommend_psychologist(severity, title)

    # Prepare recommendation data to send to frontend
    rec_data = []
    for rec in recommendations:
        rec_data.append({
            "name": rec.name,
            "specialization": rec.specialization,
            "location": rec.location,
            "contact_link": rec.contact_link
        })

    return jsonify({
        "score_message": score_message,
         "title": title,
        "severity": severity,
        "recommendations": rec_data
    })


# Mindfulness, Post request, get description, file_name from mindfulness exercise
@chatbot.route("/mindfulness", methods=["POST"])
def mindfulness():
    title = request.form["title"]
    description, file_name = get_description(title)
    return jsonify({"description": description, "file_name": file_name})





@chatbot.route("/api/recommendation", methods=["POST"])
def ajax_recommendation():
    data = request.get_json()
    title = data.get("title", "").lower()
    severity = data.get("severity", "").lower()

    issue = "depression"
    if "anxiety" in title:
        issue = "anxiety"
    elif "stress" in title:
        issue = "stress"

    recommended = Psychologist.query.filter_by(
        specialization=issue,
        severity_level=severity
    ).first()

    if recommended:
        return jsonify({
            "name": recommended.name,
            "specialization": recommended.specialization,
            "location": recommended.location or "Not specified",
            "contact_link": recommended.contact_link
        })
    else:
        return jsonify({"error": "No specialist found."})


    



@chatbot.route("/recommendation/<test_type>/<severity>")
@login_required
def show_recommendations(test_type, severity):
    test_type = test_type.lower()
    severity = severity.lower()

    # Look for matching psychologists
    matches = Psychologist.query.filter_by(
        specialization=test_type, severity_level=severity
    ).all()

    return render_template("chat/recommendations.html", matches=matches, test_type=test_type, severity=severity)