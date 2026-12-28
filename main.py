import csv
from collections import Counter
import matplotlib.pyplot as plt

# Step 1: Customer complaints
complaints = [
    "Delivery is very late, I am very angry",
    "Payment deducted but recharge not done, please refund urgently",
    "Thank you, delivery was very good and fast",
    "App is not working, it shows error again and again",
    "I forgot my password, unable to login to my account",
    "Bill amount is wrong, worst service",
    "What is my order status?",
    "Excellent support, I am very happy",
    "Parcel damaged, very bad experience",
    "Login page is slow and not loading"
]

# Step 2: Category kandupidikradhu
def get_category(text):
    text = text.lower()
    if any(word in text for word in ["delivery", "late", "parcel", "order", "damaged"]):
        return "Delivery"
    elif any(word in text for word in ["bill", "payment", "refund", "recharge", "money"]):
        return "Billing"
    elif any(word in text for word in ["app", "error", "not working", "loading", "slow"]):
        return "Technical"
    elif any(word in text for word in ["login", "password", "account"]):
        return "Account"
    else:
        return "Service"

# Step 3: Sentiment kandupidikradhu
def get_sentiment(text):
    text = text.lower()
    positive = ["good", "happy", "thank", "excellent", "fast", "great"]
    negative = ["bad", "worst", "angry", "late", "not working", "wrong", "damaged", "unable", "slow"]
    if any(word in text for word in positive):
        return "Positive"
    elif any(word in text for word in negative):
        return "Negative"
    else:
        return "Neutral"

# Step 4: Priority mudivu panradhu
def get_priority(text, sentiment):
    text = text.lower()
    urgent = ["urgent", "urgently", "immediately", "worst", "angry"]
    if sentiment == "Negative" and any(word in text for word in urgent):
        return "High"
    elif sentiment == "Negative":
        return "Medium"
    else:
        return "Low"

# Step 5: Automatic reply
def generate_response(category, sentiment, priority):
    if sentiment == "Positive":
        return "Thank you for your positive feedback. We are happy to serve you."
    if category == "Delivery":
        reply = "Sorry for the delay. We are checking your delivery status."
    elif category == "Billing":
        reply = "Sorry for the payment issue. We will check and process the refund if needed."
    elif category == "Technical":
        reply = "Sorry for the technical issue. Our team is working to fix it."
    elif category == "Account":
        reply = "Sorry for the account issue. We will help you recover your account."
    else:
        reply = "Sorry for the inconvenience. Our support team will help you."
    if priority == "High":
        reply += " Your complaint is marked as high priority."
    return reply

# Ella complaint-um process panradhu
results = []
for complaint in complaints:
    category = get_category(complaint)
    sentiment = get_sentiment(complaint)
    priority = get_priority(complaint, sentiment)
    response = generate_response(category, sentiment, priority)
    results.append([complaint, category, sentiment, priority, response])
    print("Complaint:", complaint)
    print("Category:", category, "| Sentiment:", sentiment, "| Priority:", priority)
    print("Response:", response)
    print("-" * 50)

# Step 6: Summary
categories = [r[1] for r in results]
sentiments = [r[2] for r in results]
priorities = [r[3] for r in results]
print("Total Complaints:", len(results))
print("Category Summary:", dict(Counter(categories)))
print("Sentiment Summary:", dict(Counter(sentiments)))
print("Priority Summary:", dict(Counter(priorities)))

# Step 7: CSV file la save panradhu
with open("complaints_report.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["Complaint", "Category", "Sentiment", "Priority", "Response"])
    writer.writerows(results)
print("CSV file saved: complaints_report.csv")

# Step 8: Dashboard charts
fig, axes = plt.subplots(1, 3, figsize=(15, 5))

cat_count = Counter(categories)
axes[0].bar(cat_count.keys(), cat_count.values(), color="skyblue")
axes[0].set_title("Complaints by Category")

sent_count = Counter(sentiments)
axes[1].pie(sent_count.values(), labels=sent_count.keys(), autopct="%1.1f%%")
axes[1].set_title("Sentiment Analysis")

pri_count = Counter(priorities)
axes[2].bar(pri_count.keys(), pri_count.values(), color="salmon")
axes[2].set_title("Complaints by Priority")

plt.tight_layout()
plt.savefig("dashboard.png")
plt.show()
print("Dashboard saved: dashboard.png")
