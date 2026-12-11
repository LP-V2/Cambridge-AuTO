from PIL import ImageGrab, Image
import base64, io
import win32clipboard as wclip

QUESTION_SIZE = 32
COLOURS = [
    (0, 0, 0, 255), # black
    (58, 142, 69, 255), # green
    (0, 72, 126, 255), # blue
    (15, 73, 125, 255), # blue as well?
    (196, 35, 49, 255), # red
    (70, 44, 121, 255), # purple
    (252, 179, 56, 255) # yellow
]
LINES = 20

def run():
    img = ImageGrab.grabclipboard()
    try:
        width, height = img.size
    except:
        print("No Image Found.")
        quit()

    def find_top(img, offset=0):
        h = img.height
        if offset >= h:
            return -1
        for y in range(offset, h):
            for x in range(40):
                if img.getpixel((x, y)) in COLOURS:
                    return y
        
        return -1

    def format_image(img):
        buffer = io.BytesIO()
        img.save(buffer, "PNG", dpi=(96, 96))
        b64 = base64.b64encode(buffer.getvalue()).decode()
        return f"data:image/png;base64,{b64}"

    questions = []

    while True:
        y1 = find_top(img)
        if y1 < 0:
            break
        y2 = find_top(img, offset=y1+36)
        if y2 < 0:
            break
        cropped = img.crop((0, y1-4, width, y2-4))
        questions.append(cropped)
        img = img.crop((0, y2-4, width, img.height))

    questions.append(img)

    def build_html(questions):
        output = []
        for i, img in enumerate(questions):
            output.append(f"<p><img src='{format_image(img)}'' width='{img.width}'' height='{img.height}' style='width={img.width}px; height:{img.height}px; max-width:none;'></p>")
            if i < len(questions) - 1:
                output.append("<p>&nbsp;</p>" * LINES)
        
        body = "".join(output)
        return f"<html><body>{body}</body></html>"

    html = build_html(questions)

    def set_clipboard(html):
        header = (
            "Version:0.9\r\n"
            "StartHTML:{:08d}\r\n"
            "EndHTML:{:08d}\r\n"
            "StartFragement:{:08d}\r\n"
            "EndFragment:{:08d}\r\n")

        dummy = header.format(0, 0, 0, 0)
        start_html = len(dummy)
        frag = "<!--StartFragment-->" + html + "<!--EndFragment-->"
        end_html = start_html + len(frag)
        start_frag = start_html + len("<!--StartFragment-->")
        end_frag = start_frag + len(html)
        full = header.format(start_html, end_html, start_frag, end_frag) + frag
        data = full.encode("utf-8")

        fmt = wclip.RegisterClipboardFormat("HTML Format")
        wclip.OpenClipboard()
        wclip.EmptyClipboard()
        wclip.SetClipboardData(fmt, data)
        wclip.CloseClipboard()

    set_clipboard(html)
    print("DONE")

if __name__ == "__main__":
    run()