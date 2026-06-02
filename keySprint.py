from graphics import GraphWin, Rectangle, Point, Text, Entry, color_rgb
import time
import random

text = [
    # Funny and silly
    "my fingers are dancing on the keyboard as i type this sentence",
    "why was the computer cold because it left its windows open",
    "My parrot failed the maths test",
    "Have you ever said hello world to a computer",
    
    # Motivational
    "Success is not final failure is not fatal it is the courage to continue that counts",
    "The only way to do great work is to love what you do",
    "You can take things seriously without taking them personally",
    "You must be willing to give up the life you planned in order to have the life that is waiting for you",
    "The two most important days in your life are the day you are born and the day you find out why",
    "The quality of your life is determined by the quality of your thoughts",
    "Coding turns coffee into software and ideas into reality",
    
    # Programmers jokes
    "Why do programmers prefer dark mode because light attracts bugs",
    "Why was computer cold because it left its windows open",
    "Why do programmers always mix up Halloween and Christmas because Oct 31 equals Dec 25",
    "Why do programmers like to use dark mode because light attracts bugs",
    "Programming is like a magic but you are the wizard",

    # Harder and more complex
    "functions are like recipes you write the instructions once but then you can use them over and over whenever you want",
    "lists are amazing because you can store anything inside them like numbers words or even other lists inside lists inside lists",
    "if you can type this entire sentence without making a single mistake you deserve a medal made of pure chocolate gold",
    "the quick brown fox jumps over the lazy dog is a pangram that contains every letter of the alphabet at least once making it a great sentence for testing typing skills and keyboard layouts",
    "Once upon a time there was a programmer who could type one hundred words per minute and everyone in the kingdom was amazed by their incredible keyboard skills and lightning fast fingers",
    
    # Modification of Standart Text 
    "The quick brown fox jumps over the lazy dog",
    "The quick brown fox jumps over the lazy dog multiple times to show off its amazing typing skills and speed on the keyboard",
    "the quick brown fox forgot what he was doing and the lazy dog ate his homework",
    "the quick brown fox is so fast that it can type the entire alphabet in just a few seconds while the lazy dog is still trying to find the letter a on the keyboard",

    # Simple and easy
    "hello world",
    "Python is a just a snake but it can teach you a lot about programming and problem solving",
    "Python is a great programming language",
    "Code in Place is a fun course to learn programming",
    "Karel is just a robot but it can teach you a lot about programming and problem solving",
    "Have you ever wondered why Karel can't turn right because it only knows how to turn left"
]

# Function to calculate words per munute and time taken
def calculate_speed(start_time,end_time,typed_words):
    time_taken = end_time-start_time

    if time_taken > 0:
        wpm = int((typed_words/time_taken)*60)
    else:
        wpm = 0
    return wpm,time_taken

# Function to calculate accuracy
def calculate_accuracy(original_text,typed_text):
    correct = 0

# why min(len(original_text),len(typed_text)) because if the user types less than the original text we want to compare only the characters they typed and if they type more we want to compare only the characters in the original text
    for i in range(min(len(original_text),len(typed_text))):
        if original_text[i] == typed_text[i]:
            correct += 1

    if len(original_text) > 0:
        accuracy = (correct/len(original_text))*100
    else:
        accuracy = 0
    return accuracy

def get_performance_message(wpm,accuracy):
    if wpm >= 60 and accuracy >= 90:
        return "Amazing job! you are a Typing Master!"
    elif wpm >= 60 and accuracy >= 80:
        return "Great job! you are a Typing Pro!"
    elif wpm >= 60 and accuracy < 70:
        return "Super fast but slow down! Accuracy needs work!"
    elif wpm >= 40 and accuracy >= 90:
        return "Great progress! You're getting there!"
    elif wpm >= 40 and accuracy >= 80:
        return "Not bad! you have decent speed and accuracy but there is room for improvement!"
    elif wpm >= 40 and accuracy >= 70:
        return "Quite good! you have decent speed but your accuracy needs improvement!"
    elif wpm >= 20 and accuracy >= 90:
        return "Your accuracy is right on point but your speed needs improvement!"
    elif wpm >= 20 and accuracy >= 80:
        return "You can improve your speed but your accuracy is decent!"
    elif wpm >= 20 and accuracy < 70:
        return "Keep practicing! Both speed and accuracy will improve!"
    else:
        return "You are on the right track! Keep practicing!"

# Wrap text
def wrap_text(text, max_chars=55):
    words = text.split()
    lines = []
    current_line = ""
    for word in words:
        if len(current_line + " " + word) <= max_chars:
            if current_line:
                current_line += " " + word
            else:
                current_line = word
        else:
            lines.append(current_line)
            current_line = word
    if current_line:
        lines.append(current_line)
    return "\n".join(lines)

def get_entry_text(entry):
    """Get text from Entry widget"""
    return entry.getText()

#Function to start the test 
def start_test():
    global start_time,current_text,display_text,input_box,result_display,is_testing

    current_text = random.choice(text)

    wrapped = wrap_text(current_text, 55)
    display_text.setText(wrapped)
    display_text.setFill("green")
    input_box.setText("")
    input_box.setFill("white")
    result_display.setText("Time Started : Start typing...")
    result_display.setFill("Purple")
    

    start_time = time.time()
    is_testing = True

# Function to check the results 
def check_results():
    global is_testing

    if is_testing == False:
        return
    
    end_time = time.time()

    typed_text = input_box.getText()
    
    word_list = typed_text.split()
    word_count = len(word_list)

    wpm,time_taken = calculate_speed(start_time,end_time,word_count)
    accuracy = calculate_accuracy(current_text,typed_text)

    results = {
        "time": round(time_taken,2),
        "words": word_count,
        "wpm": wpm,
        "accuracy": round(accuracy,2),
    }

    message = get_performance_message(wpm,accuracy)

    result_text = f"Results : \n"
    result_text += f"Time Taken : {results['time']} seconds\n"
    result_text += f"Words Typed : {results['words']} words\n"
    result_text += f"Words Per Minute (WPM) : {results['wpm']} wpm\n"
    result_text += f"Accuracy : {results['accuracy']}%\n"
    result_text += f"Performance : {message}"

    result_display.setText(result_text)
    result_display.setFill("blue")

    input_box.setFill("gray")
    is_testing = False

def reset_test():
    global is_testing, current_text, display_text, input_box, result_display

    display_text.setText("Click 'Start Test'to begin the test")
    display_text.setFill("red")
    result_display.setText("Ready to test your typing skills")
    result_display.setFill("blue")
    input_box.setText("")
    input_box.setFill("white")

    is_testing = False
    current_text =""

def main():
    global start_time, is_testing, current_text, display_text, input_box, result_display
    
    # Smaller window that fits on any screen
    win = GraphWin("Key Sprint", 750, 520)
    win.setBackground(color_rgb(240, 240, 240))

    # Title - moved up
    title = Text(Point(375, 30), "Key Sprint - Test Your Typing Speed and Accuracy")
    title.setSize(14)
    title.setStyle("bold")
    title.setFill(color_rgb(50, 50, 150))
    title.draw(win)

    # Instruction - moved up
    instruction = Text(Point(375, 60), "Type the text below as fast and accurately as you can!")
    instruction.setSize(11)
    instruction.draw(win)

    # Sample text box - moved up and made smaller
    box_bg = Rectangle(Point(50, 90), Point(700, 155))
    box_bg.setFill("white")
    box_bg.setOutline("black")
    box_bg.draw(win)

    display_text = Text(Point(375, 122), "Click 'Start Test' to begin")
    display_text.setSize(10)
    display_text.setFill("red")
    display_text.draw(win)

    # Input label - moved up
    input_label = Text(Point(375, 185), "Your Typing Area:")
    input_label.setSize(11)
    input_label.draw(win)

    # Input box background - moved up
    input_bg = Rectangle(Point(50, 200), Point(700, 275))
    input_bg.setFill("white")
    input_bg.setOutline("black")
    input_bg.draw(win)

    # Input box - moved up
    input_box = Entry(Point(375, 237), 70)
    input_box.setSize(10)
    input_box.draw(win)

    # Results background - moved up
    result_bg = Rectangle(Point(50, 310), Point(700, 410))
    result_bg.setFill(color_rgb(220, 220, 225))
    result_bg.setOutline("black")
    result_bg.draw(win)

    # Results display - moved up
    result_display = Text(Point(375, 360), "Ready to test your typing skills")
    result_display.setSize(10)
    result_display.setFill("blue")
    result_display.draw(win)

    # Start button - moved up
    start_button = Rectangle(Point(80, 450), Point(210, 485))
    start_button.setFill("green")
    start_button.setOutline("darkgreen")
    start_button.draw(win)
    start_text = Text(Point(145, 467), "START TEST")
    start_text.setSize(10)
    start_text.setStyle("bold")
    start_text.setFill("white")
    start_text.draw(win)

    # Check button - moved up
    check_button = Rectangle(Point(270, 450), Point(400, 485))
    check_button.setFill("blue")
    check_button.setOutline("dark blue")
    check_button.draw(win)
    check_text = Text(Point(335, 467), "CHECK RESULT")
    check_text.setSize(10)
    check_text.setStyle("bold")
    check_text.setFill("white")
    check_text.draw(win)

    # Reset button - moved up
    reset_button = Rectangle(Point(460, 450), Point(590, 485))
    reset_button.setFill("red")
    reset_button.setOutline("dark red")
    reset_button.draw(win)
    reset_text = Text(Point(525, 467), "RESET")
    reset_text.setSize(10)
    reset_text.setStyle("bold")
    reset_text.setFill("white")
    reset_text.draw(win)

    # Initialize variables
    start_time = 0
    is_testing = False
    current_text = ""
    
    # Main event loop - updated button coordinates
    while True:
        click = win.getMouse()
        click_x = click.getX()
        click_y = click.getY()

        # Start button (80-210, 450-485)
        if 80 <= click_x <= 210 and 450 <= click_y <= 485:
            start_test()
        # Check button (270-400, 450-485)
        elif 270 <= click_x <= 400 and 450 <= click_y <= 485:
            check_results()
        # Reset button (460-590, 450-485)
        elif 460 <= click_x <= 590 and 450 <= click_y <= 485:
            reset_test()

if __name__ == "__main__":
    main()
    











