# Cambridge AuTO

Cambridge AuTO is a tool that splits a screenshot of questions from Cambridge GO into individual questions and copies them to the clipboard to be pasted into OneNote.

# Libraries

- PIL (pip install pillow)
- base64
- io
- win32clipboard (pip install pywin32)

# Usage

- Take a screenshot of the set of questions
- Run the code
- Paste into OneNote
- Ensure screenshots are reasonable, with the question circles in the first ~40px of the image width.
- The program may not work for exercises with touching questions.
- To change the space between questions, change LINES to the desired number of text lines.

# Screen size considerations

On laptops with a higher resolution (new laptops), change QUESTION_SIZE to 45.
