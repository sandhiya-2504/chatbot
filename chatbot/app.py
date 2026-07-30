# # from flask import Flask, render_template, request

# # app = Flask(__name__)

# # # Chatbot logic
# # def chatbot_response(message):
# #     message = message.lower()

# #     if "hello" in message:
# #         return "Hello! How can I help you?"
# #     elif "hi" in message:
# #         return "Hi there!"
# #     elif "how are you" in message:
# #         return "I'm doing great! What about you?"
# #     elif "your name" in message:
# #         return "I am your AI Chatbot."
# #     elif "bye" in message:
# #         return "Goodbye! Have a nice day!"
# #     else:
# #         return "Sorry, I didn't understand that. Please try again."

# # # Route
# # @app.route('/', methods=['GET', 'POST'])
# # def home():
# #     user_message = ""
# #     reply = ""

# #     if request.method == "POST":
# #         user_message = request.form['message']
# #         reply = chatbot_response(user_message)

# #     return render_template("index.html", user_message=user_message, reply=reply)

# # # Run
# # if __name__ == "__main__":
# #     app.run(debug=True)







# from flask import Flask, render_template, request

# app = Flask(__name__)

# @app.route('/', methods=['GET', 'POST'])
# def home():

#     reply = ""
#     user_message = ""

#     if request.method == "POST":

#         user_message = request.form['message']
#         message = user_message.lower()

#         # Tamil chatbot replies
#         if "hello" in message or "hi" in message:
#             reply = "வணக்கம்! நான் உங்களுக்கு எப்படி உதவலாம்?"

#         elif "how are you" in message:
#             reply = "நான் நன்றாக இருக்கிறேன்! நீங்கள் எப்படி இருக்கிறீர்கள்?"

#         elif "your name" in message:
#             reply = "நான் ஒரு AI Chatbot "

#         elif "bye" in message:
#             reply = "பிரியாவிடை! நல்ல நாளாக இருக்கட்டும் "

#         elif "python" in message:
#             reply = "Python ஒரு programming language ஆகும்."

#         elif "sql" in message:
#             reply = "SQL database-ஐ manage செய்ய பயன்படுத்தப்படுகிறது."

#         elif "html" in message:
#             reply = "HTML webpage உருவாக்க பயன்படுத்தப்படுகிறது."

#         else:
#             reply = "மன்னிக்கவும், எனக்கு புரியவில்லை."

#     return render_template(
#         'index.html',
#         reply=reply,
#         user_message=user_message
#     )

# if __name__ == '__main__':
#     app.run(debug=True)


from flask import Flask, render_template, request

app = Flask(__name__)

# Chatbot logic
def chatbot_response(message):
    message = message.lower()

    if "hello" in message:
        return "Hello! How can I help you?"
    elif "hi" in message:
        return "Hi there!"
    elif "how are you" in message:
        return "I'm doing great! What about you?"
    elif "your name" in message:
        return "I am your AI Chatbot."
    elif "bye" in message:
        return "Goodbye! Have a nice day!"
    else:
        return "Sorry, I didn't understand that. Please try again."

# Route
@app.route('/', methods=['GET', 'POST'])
def home():
    user_message = ""
    reply = ""

    if request.method == "POST":
        user_message = request.form['message']
        reply = chatbot_response(user_message)

    return render_template("index.html", user_message=user_message, reply=reply)

# Run
if __name__ == "__main__":
    app.run(debug=True)