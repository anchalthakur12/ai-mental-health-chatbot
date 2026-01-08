from app import app
from ChatbotWebsite import db
from ChatbotWebsite.models import Psychologist

# Sample psychologist data
psychologists = [
    Psychologist(
        name="Dr. Aditi Sharma",
        specialization="depression",
        severity_level="severe",
        location="Delhi",
        contact_link="https://www.google.com/maps?q=Dr+Aditi+Sharma+Delhi"
    ),
    Psychologist(
        name="Dr. Ramesh Verma",
        specialization="anxiety",
        severity_level="severe",
        location="Mumbai",
        contact_link="https://www.google.com/maps?q=Dr+Ramesh+Verma+Mumbai"
    ),
    Psychologist(
        name="Dr. Sneha Kapoor",
        specialization="stress",
        severity_level="mild",
        location="Bangalore",
        contact_link="https://www.google.com/maps?q=Dr+Sneha+Kapoor+Bangalore"
    ),
    Psychologist(
        name="Dr. Kunal Mehra",
        specialization="depression", 
        severity_level="moderate", 
        location="Chennai", 
        contact_link="https://www.google.com/maps?q=Dr+Kunal+Mehra+Chennai"
    ),
    Psychologist(
        name="Dr. Neha Bhatia", 
        specialization="anxiety", 
        severity_level="mild", 
        location="Pune", 
        contact_link="https://www.google.com/maps?q=Dr+Neha+Bhatia+Pune"
    ),
    Psychologist(
        name="Dr. Arjun Sinha", 
        specialization="stress", 
        severity_level="moderate", 
        location="Kolkata", 
        contact_link="https://www.google.com/maps?q=Dr+Arjun+Sinha+Kolkata"
    ),
    Psychologist(
        name="Dr. Meera Joshi", 
        specialization="depression", 
        severity_level="severe", 
        location="Hyderabad", 
        contact_link="https://www.google.com/maps?q=Dr+Meera+Joshi+Hyderabad"
    ),
    Psychologist(
        name="Dr. Rajeev Khanna", 
        specialization="anxiety", 
        severity_level="moderate", 
        location="Ahmedabad", 
        contact_link="https://www.google.com/maps?q=Dr+Rajeev+Khanna+Ahmedabad"
        ),
    Psychologist(
        name="Dr. Tanvi Desai", 
        specialization="stress", 
        severity_level="severe", 
        location="Jaipur", 
        contact_link="https://www.google.com/maps?q=Dr+Tanvi+Desai+Jaipur"
    ),
    Psychologist(
        name="Dr. Sameer Patil", 
        specialization="depression", 
        severity_level="mild", 
        location="Nagpur", 
        contact_link="https://www.google.com/maps?q=Dr+Sameer+Patil+Nagpur"
    ),
    Psychologist(
        name="Dr. Priya Menon", 
        specialization="anxiety", 
        severity_level="severe", 
        location="Lucknow", 
        contact_link="https://www.google.com/maps?q=Dr+Priya+Menon+Lucknow"
    ),
    Psychologist(
        name="Dr. Vikram Rao", 
        specialization="stress", 
        severity_level="moderate", 
        location="Chandigarh", 
        contact_link="https://www.google.com/maps?q=Dr+Vikram+Rao+Chandigarh"
    ),
    Psychologist(
        name="Dr. Kavita Rao", 
        specialization="depression", 
        severity_level="moderate", 
        location="Bhopal", 
        contact_link="https://www.google.com/maps?q=Dr+Kavita+Rao+Bhopal"
    ),
    Psychologist(
        name="Dr. Aniket Malhotra", 
        specialization="anxiety", 
        severity_level="mild", 
        location="Indore", 
        contact_link="https://www.google.com/maps?q=Dr+Aniket+Malhotra+Indore"
    ),
    Psychologist(
        name="Dr. Bhavna Nair", 
        specialization="stress", 
        severity_level="severe", 
        location="Patna", 
        contact_link="https://www.google.com/maps?q=Dr+Bhavna+Nair+Patna"
    ),
    Psychologist(
        name="Dr. Deepak Yadav", 
        specialization="depression", 
        severity_level="severe", 
        location="Surat", 
        contact_link="https://www.google.com/maps?q=Dr+Deepak+Yadav+Surat"
    ),
    Psychologist(
        name="Dr. Sonal Jain", 
        specialization="anxiety", 
        severity_level="moderate", 
        location="Ranchi", 
        contact_link="https://www.google.com/maps?q=Dr+Sonal+Jain+Ranchi"
    ),
    Psychologist(
        name="Dr. Niraj Gupta", 
        specialization="stress", 
        severity_level="mild", 
        location="Coimbatore", 
        contact_link="https://www.google.com/maps?q=Dr+Niraj+Gupta+Coimbatore"
    ),
    Psychologist(
        name="Dr. Anjali Das", 
        specialization="depression", 
        severity_level="mild", 
        location="Guwahati", 
        contact_link="https://www.google.com/maps?q=Dr+Anjali+Das+Guwahati"
    ),
    Psychologist(
        name="Dr. Harshita Reddy", 
        specialization="anxiety", 
        severity_level="severe", 
        location="Thiruvananthapuram", 
        contact_link="https://www.google.com/maps?q=Dr+Harshita+Reddy+Thiruvananthapuram")

]

with app.app_context():
    db.session.bulk_save_objects(psychologists)
    db.session.commit()
    print("✅ Psychologists inserted successfully!")
