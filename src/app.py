import llm_api
import customtkinter as ctk
import threading

#initializing openai client
client = llm_api.LLMEngine()

#appearance
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

#initializing the canvas
app = ctk.CTk()
app.geometry("800x600")
app.title("LLM Learning Assistant")

chat_history = ctk.CTkScrollableFrame(app, width=750, height=450, fg_color="transparent")
chat_history.pack(pady=20)

#adding title label
title = ctk.CTkLabel(chat_history, text="Welcome to the Learning Assistant!", font=("Arial", 24))
title.pack(pady=50)

#only inputs have bubbles
def add_message_bubble(text):
    input_container = ctk.CTkFrame(chat_history, fg_color="transparent")
    input_container.pack(fill="x", pady=5)

    bubble = ctk.CTkFrame(input_container, fg_color='#1f538d', corner_radius=15)
    bubble.pack(side="right", padx=10)

    input_label = ctk.CTkLabel(bubble, text=text, wraplength=500, justify="left", font=("Arial", 14))
    input_label.pack(padx=15, pady=10)

    chat_history._parent_canvas.yview_moveto(1.0)

#feedback while api is working
def add_waiting_notification():
    response_container = ctk.CTkFrame(chat_history, fg_color="transparent")
    response_container.pack(fill="x", pady=10)

    label = ctk.CTkLabel(response_container, text="Thinking for the answer...", text_color="gray", font=("Arial", 14, "italic"))
    label.pack(side="left", padx=10)

    chat_history._parent_canvas.yview_moveto(1.0)
    return response_container

#only for outputs
def add_answer_message(text):
    output_container = ctk.CTkFrame(chat_history, fg_color="transparent")
    output_container.pack(fill="x", pady=10)

    label = ctk.CTkLabel(output_container, text=text, wraplength=700, justify="left", font=("Arial", 14))
    label.pack(side="left", padx=10)

    chat_history._parent_canvas.yview_moveto(1.0)

input_frame = ctk.CTkFrame(app, fg_color="transparent")
input_frame.pack(pady=10, fill="x", padx=25)

user_input = ctk.CTkEntry(input_frame, width=600, placeholder_text="Ask a question...", font=("Arial", 14))
user_input.pack(side="left", padx=10)

def send_message():
    message = user_input.get()
    if not message:
        return
    
    title.destroy()
    add_message_bubble(message)
    
    user_input.delete(0, "end")

    loading_response = add_waiting_notification()

    def fetch_response():
        try:
            reply = client.get_api_response(user_input=message)
            """
            response = client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[
                    {"role": "system", "content": "You are a helpful university tutor. Explain concepts step by step. NEVER use Markdown or LaTeX formatting. Use plain text and standard unicode characters for math."},
                    {"role": "user", "content": message}
                ]
            )
            reply = response.choices[0].message.content
            """

            loading_response.destroy()

            add_answer_message(reply)

        except Exception as e:
            loading_response.destroy()
            add_answer_message(f"System Error: {e}")

    #running fetch_response method in a separate thread
    threading.Thread(target=fetch_response).start()

#send button
send_button = ctk.CTkButton(input_frame, text="Send", command=send_message, font=("Arial", 14))
send_button.pack(side="right", padx=10)

#running
app.mainloop()