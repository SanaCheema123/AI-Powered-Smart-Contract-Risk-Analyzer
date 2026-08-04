def load_text(file):

    content=file.read()

    try:

        return content.decode("utf-8")

    except:

        return str(content)