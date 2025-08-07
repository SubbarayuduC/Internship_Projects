
import random

responses = { "greeting": ["Hello!", "Hi there!", "Greetings!", "Howdy!", "Hey!", "What's up?", "Good to see you!"],
             "how_are_you": ["I'm doing great! Thanks for asking.", "I'm just a bot, but I'm feeling awesome!", "All good here. How about you?"],
             "farewell": ["Goodbye!", "See you later!", "Take care!", "Bye!", "Catch you later!"],
             "thanks": ["You're welcome!", "No problem!", "Anytime!", "My pleasure!", "Glad to help!"],
             "help": ["How can I assist you?", "I'm here to help!", "What do you need help with?"],
             "contact": ["You can reach us at support@example.com", "+1-234-567-8901", "Chat with us live on our website!"]}
def roy_chatbot():
    print("\U0001F44B Hi! I’m Roy, your AI learning assistant.")
    name = input("👉 What's your name? ")
    print(f"😊 Nice to meet you, {name}!")

    # Course details
    course_info = {
        "1": {
            "name": "Python for Data Science",
            "description": "Learn Python basics, data manipulation, and analytics using Pandas, NumPy, and visualization tools.",
            "salary": "₹6–10 LPA (India), $70k–$110k (Global)",
            "stats": "Past: High demand since 2015. Future: Expected to grow 28% by 2030 due to AI adoption."
        },
        "2": {
            "name": "Machine Learning with Python",
            "description": "Master algorithms like regression, decision trees, clustering, and model deployment techniques.",
            "salary": "₹8–15 LPA (India), $90k–$130k (Global)",
            "stats": "Past: Rapid rise since 2017. Future: Strong 40% growth expected by 2032 as automation increases."
        },
        "3": {
            "name": "AI Fundamentals",
            "description": "Understand neural networks, NLP, computer vision, and AI ethics to build intelligent systems.",
            "salary": "₹10–20 LPA (India), $100k–$150k (Global)",
            "stats": "Past: AI jobs doubled from 2018–2023. Future: Demand expected to triple by 2035."
        },
        "4": {
            "name": "Data Visualization with Power BI",
            "description": "Learn to create interactive dashboards, data storytelling, and business intelligence reports.",
            "salary": "₹5–9 LPA (India), $60k–$90k (Global)",
            "stats": "Past: BI tools widely adopted by 2020. Future: Continuous growth as businesses rely on analytics."
        }
    }

    # Step 1: Show courses
    print("\n📚 Here are the courses you can explore:")
    for key, val in course_info.items():
        print(f"{key}. {val['name']}")

    selected_course = input("\n👉 Please select a course by number: ")

    if selected_course in course_info:
        course = course_info[selected_course]
        print(f"\n✅ You selected: {course['name']}")
        print(f"📖 Description: {course['description']}")
        print(f"💰 Avg Salary: {course['salary']}")
        print(f"📊 Job Market Stats: {course['stats']}")
    else:
        print("❌ Invalid selection. Restart the chatbot.")
        return

    # Support Options
    options = {
        "1": "Whom do I contact in case I need Project Assistance?",
        "2": "What are the features of Job Assistance program? (India Geo Learner)",
        "3": "Can I get project extension?",
        "4": "Having Attendance marking issue with live sessions?",
        "5": "I have completed all the requirements, but my certificate is still locked.",
        "6": "How to book an exam?"
    }

    descriptions = {
        "1": "📌 Contact the Project Support team via Support Portal or email support@example.com.",
        "2": "📌 Job Assistance includes resume building, mock interviews, and placement opportunities.",
        "3": "📌 Request a project extension by submitting a ticket before the deadline.",
        "4": "📌 Attendance issues? Raise a support request with your session details.",
        "5": "📌 Certificate unlocks after verification; if delayed, raise a support ticket.",
        "6": "📌 Book exams from Dashboard → Exams → Schedule Exam."
    }

    # Contact Info as Options
    contact_options = {
        "1": "📧 Email Support: support@example.com",
        "2": "📞 Call Support: +91-9876543210",
        "3": "💬 Live Chat: Available on the Learner Dashboard",
        "4": "🎟️ Raise a Ticket: Go to Help Center → Submit Ticket"
    }

    # Step 3: Multiple query loop
    while True:
        print("\n💡 How can I help you today? Choose an option number or type 'exit' to quit:")
        for k, v in options.items():
            print(f"{k}. {v}")

        choice = input("\n👉 Enter your choice: ").lower()
        if choice == "exit":
            break

        if choice in descriptions:
            print(f"\n{descriptions[choice]}")
        else:
            print("❌ Invalid option. Try again.")
            continue

        # Ask if satisfied
        satisfied = input("\n❓ Are you satisfied with this solution? (yes/no): ").lower()
        if satisfied == "yes":
            continue
        else:
            print("\n🔹 Sorry to hear that. Please choose a contact method:")
            for k, v in contact_options.items():
                print(f"{k}. {v}")

            contact_choice = input("\n👉 Select contact option: ")
            if contact_choice in contact_options:
                print(f"\n✅ {contact_options[contact_choice]}")
            else:
                print("❌ Invalid selection.")

            print("\n👍 You can type 'ask roy' anytime for further help.")
            break

    print("✨ Thank you for chatting with me! Have a great day! 🚀")

# Run chatbot
roy_chatbot()
