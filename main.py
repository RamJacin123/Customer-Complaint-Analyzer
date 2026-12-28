import csv
complaints = [
    {"id": 1, "name": "Arun", "text": "payment refund"},
    {"id": 2, "name": "Priya", "text": "app login error"},
    {"id": 3, "name": "Kumar", "text": "delivery late angry"},
    {"id": 4, "name": "Sneha", "text": "thank you excellent service"},
    {"id": 5, "name": "Rahul", "text": "internet slow disconnecting"},
    {"id": 6, "name": "Divya", "text": "account password change"},
    {"id": 7, "name": "Vijay", "text": "worst service urgent"},
    {"id": 8, "name": "Anitha", "text": "good product delivery late"},
    {"id": 9, "name": "Karthik", "text": "bill amount wrong"},
    {"id": 10, "name": "Meena", "text": "app crashes error"},
]
def get_category(text):
    text = text.lower()
    if "payment" in text or "refund" in text or "bill" in text:
        return "Billing"
    elif "app" in text or "login" in text or "error" in text or "internet" in text:
        return "Technical"
    elif "delivery" in text or "late" in text:
        return "Delivery"
    elif "account" in text or "password" in text:
        return "Account"
    elif "service" in text:
        return "Service"
    else:
        return "General"
def get_sentiment(text):
    text = text.lower()
    if "thank" in text or "excellent" in text or "good" in text:
        return "Positive"
    elif "angry" in text or "worst" in text or "late" in text or "error" in text or "slow" in text or "wrong" in text or "crashes" in text:
        return "Negative"
    else:
        return "Neutral"
def get_priority(text):
    text = text.lower()
    if "urgent" in text or "angry" in text or "worst" in text:
        return "High"
    elif "late" in text or "error" in text or "slow" in text or "crashes" in text:
        return "Medium"
    else:
        return "Low"
high_count = 0
for c in complaints:
              print(c["id"], c["name"], get_category(c["text"]), get_sentiment(c["text"]), get_priority(c["text"]))
              if get_priority(c["text"]) == "High":
                 high_count = high_count + 1

print("Total complaints:", len(complaints))              
print("High priority:", high_count)
with open("output.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["id", "name", "category", "sentiment", "priority"])
    for c in complaints:
        writer.writerow([c["id"], c["name"], get_category(c["text"]), get_sentiment(c["text"]), get_priority(c["text"])])
        print("Saved to output.csv")