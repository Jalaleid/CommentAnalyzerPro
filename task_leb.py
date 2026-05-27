import re
import requests
from bs4 import BeautifulSoup
from nltk.sentiment import SentimentIntensityAnalyzer
from customtkinter import *
import tkinter as tk
import customtkinter as ctk
from PIL import ImageTk, Image
import unicodedata


# Create the main application window
app = CTk()
app.geometry("800x600")
app.title("Comments Analyzer")
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")
earthquake_keywords = [
    "earthquake", "quake", "seismic", "tremor", "magnitude", "epicenter",
    "aftershock", "fault line", "seismology", "richter scale", "tsunami"
]
sports_keywords = ["sports", "sport", "athletics", "games", "game", "competition", "League", "league"
                   "tournament", "match", "player", "stadium", "championship",
                   "football", "team",
                   "soccer", "baseball", "tennis", "golf", "cricket",
                   "rugby", "swimming", "cycling", "boxing", "hockey", "volleyball", "skiing",
                   "surfing", "gymnastics",
                   "Olympics", "FIFA World Cup", "NBA", "NFL", "MLB", "UEFA Champions League",
                   "Wimbledon", "Tour de France", "Super Bowl", "Commonwealth Games", "fifa", "euro", "uefa"
                   "basketball"]


def decode_comment(comment):
    return comment.encode().decode('unicode_escape')

def hide_frame(frame_to_hide):
    """Hide the specified frame."""
    frame_to_hide.destroy()


def parse_comment_results(html):
    results = []
    soup = BeautifulSoup(html, 'html.parser')
    body_text = str(soup.contents[-2])
    regex = r'"body":{"text":"(.*?)"'
    matches = re.findall(regex, body_text)
    for match in matches:
        results.append(match)

    pattern = r'"message":{"text":"(.*?)"}'

    mat = re.findall(pattern, body_text)
    # print(mat)
    is_earthquake = any(keyword in mat[0].lower()
                        for keyword in earthquake_keywords)

    is_sports = any(keyword in mat[0].lower() for keyword in sports_keywords)
    print("Is about earthquake:", is_earthquake)

    print("Is about sports:", is_sports)
    return results, is_earthquake, is_sports


def facebook_scrap(url):
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/62.0.3202.94 Safari/537.36',
        'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,image/apng,*/*;q=0.8',
        'Accept-Language': 'en-US,en;q=0.9,lt;q=0.8,et;q=0.7,de;q=0.6'
    }
    response = requests.get(url, headers=headers)
    if response.status_code != 200:
        return {'search': []}
    response.encoding = response.apparent_encoding
    results, is_earthquake, is_sports = parse_comment_results(response.text)
    # results = {results['search']}
    return results, is_earthquake, is_sports


def split_string_with_word_wrap(string, line_length):
    words = string.split()
    lines = []
    current_line = ""

    for word in words:
        if len(current_line + word) <= line_length:
            current_line += word + " "
        else:
            lines.append(current_line.rstrip())
            current_line = word + " "
            if len(lines) >= 4:
                res = "\n".join(lines)
                res = res[:-3] + "..."
                return res

    if current_line:
        lines.append(current_line.rstrip())

    return "\n".join(lines)


frame = None


def create_frame():
    """
    Create the inner frame and its UI elements.
    """
    global frame
    if frame:
        frame.destroy()
    frame = CTkFrame(master=l1, height=600, width=800, corner_radius=15)
    frame.place(relx=0.5, rely=0.5, anchor=ctk.CENTER)

    label = CTkLabel(master=frame, text="Enter Facebook Post URL",
                     font=("Century Gothic", 20))
    label.place(relx=0.5, rely=0.1, anchor=tk.CENTER)

    text_field = ctk.CTkEntry(master=frame, corner_radius=5)
    text_field.place(relx=0.5, rely=0.1, anchor=tk.CENTER)

    label2 = CTkLabel(
        master=frame, text="<Analyze Post Comments>", font=("Century Gothic", 10))
    label2.place(relx=0.5, rely=0.1, anchor=tk.CENTER)

    def fetch_comments():
        button.configure(text="Loading...", state="disabled")
        app.update()
        """
        Fetch and analyze the comments, then display the results.
        """
        url = text_field.get()

        try:
            comments, is_earthquake, is_sports = facebook_scrap(url)
        except:
            comments, is_earthquake, is_sports = [], False, False
        if is_earthquake or is_sports:
            button.pack_forget()
            analyzer = SentimentIntensityAnalyzer()

            wrapped_comments = [
                split_string_with_word_wrap(comment, 30) for comment in comments[:3]
            ]

            comment_sentiment = {}
            for comment in wrapped_comments:
                comment = ''.join(
                    char for char in comment if unicodedata.category(char) != 'So')

                sentiment = analyzer.polarity_scores(comment)
                print(comment)
                if sentiment["compound"] > 0.05:
                    comment_sentiment[comment] = "Positive"
                elif sentiment["compound"] < 0.05:
                    comment_sentiment[comment] = "Negative"
                else:
                    comment_sentiment[comment] = "Neutral"
            hide_frame(frame)

            create_result_frame(comment_sentiment)
        else:
            button.configure(text="Analyze", state="normal")
            label2.configure(text="Don't support this type of post",
                             font=("Century Gothic", 20))
            text_field.delete("1.0", tk.END)
            app.update()

    button = ctk.CTkButton(frame, text="Analyze", command=fetch_comments)
    button.place(relx=0.5, rely=0.5,)

    for widget in [label, text_field]:
        widget.pack(expand=True, pady=30, padx=80)
    button.pack(expand=True, pady=10, padx=80)
    label2.pack(expand=True, pady=50, padx=80)


def create_result_frame(comment_sentiments):
    frame = ctk.CTkFrame(master=l1, width=400, height=440, corner_radius=15)
    frame.place(relx=0.5, rely=0.5, anchor=tk.CENTER)

    label = ctk.CTkLabel(
        master=frame, text="Our Customer Emotions are:", font=('Century Gothic', 20))
    label.place(relx=0.5, rely=0.125, anchor=tk.CENTER)

    table_frame = ctk.CTkFrame(master=frame)
    table_frame.place(relx=0.5, rely=0.45, anchor=tk.CENTER)

    header1 = ctk.CTkLabel(
        master=table_frame, text="The Comment", font=("Century Gothic", 14, "bold"))
    header1.grid(row=0, column=0, padx=20, pady=10)
    header2 = ctk.CTkLabel(
        master=table_frame, text="Emotion", font=("Century Gothic", 14, "bold"))
    header2.grid(row=0, column=1, padx=20, pady=10)

    for i, (comment, sentiment) in enumerate(comment_sentiments.items(), start=1):
        comment = decode_comment(comment)
        label = ctk.CTkLabel(
            master=table_frame, text=comment, font=("Century Gothic", 12))
        label.grid(row=i, column=0, padx=20, pady=10)
        count = ctk.CTkLabel(
            master=table_frame, text=sentiment, font=("Century Gothic", 12))
        count.grid(row=i, column=1, padx=20, pady=10)

    def goBack():
        frame.destroy()
        create_frame()
    button = ctk.CTkButton(frame, text="Back", command=goBack)
    button.place(relx=0.5, rely=0.9, anchor=tk.CENTER)


# Load the background image and add it to the main window
img1 = ImageTk.PhotoImage(Image.open(
    "emotion.png"))
l1 = ctk.CTkLabel(master=app, image=img1)
l1.place(relx=0.5, rely=0.5, anchor=ctk.CENTER)

# Create the inner frame and start the main event loop
create_frame()
app.resizable(False, False)
app.mainloop()
