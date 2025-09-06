import pyautogui
import time
import pyperclip
from openai import OpenAI


client = OpenAI(
    api_key="Your OpenAI API key",
)

command = """ Paste your previous chat history"""



def is_last_message_from_sender(chat_log, sender_name="Sender name"):
    lines = chat_log.strip().split('\n')
    if not lines:
        return False
    last_line = lines[-1]
    try:
        sender = last_line.split('] ')[1].split(':')[0]
        return sender_name in sender
    except IndexError:
        return False


pyautogui.click(969,855)
time.sleep(1)

while True:
    time.sleep(5)
    pyautogui.moveTo(488,88)
    pyautogui.dragTo(685,756, duration=2.0, button='left')
    pyautogui.hotkey('command','c')
    time.sleep(2)
    pyautogui.click(800,749)
    chat_history = pyperclip.paste()

    print(chat_history)
    print(is_last_message_from_sender(chat_history))
    if is_last_message_from_sender(chat_history):
            completion = client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[
                    {"role": "system", "content": "You are a person named <Your name> who speaks Hindi as well as English. He is from India and is a student."},
                    {"role": "user", "content": command},
                    {"role": "user", "content": chat_history}
                ]
            )
            response = completion.choices[0].message.content
            pyperclip.copy(response)

            pyautogui.click(800,800)
            time.sleep(1)

            pyautogui.hotkey('command','v')
            time.sleep(1)

            pyautogui.press('enter')



    


