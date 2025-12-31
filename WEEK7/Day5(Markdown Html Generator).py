def markdown_to_html(md_text):
    html = []

    for line in md_text.splitlines():
        line = line.strip()

        if line.startswith("### "):
            html.append(f"<h3>{line[4:]}</h3>")
        elif line.startswith("## "):
            html.append(f"<h2>{line[3:]}</h2>")
        elif line.startswith("# "):
            html.append(f"<h1>{line[2:]}</h1>")
        elif line.startswith("- "):
            html.append(f"<li>{line[2:]}</li>")
        elif line:
            html.append(f"<p>{line}</p>")

    final_html = []
    inside_list = False

    for l in html:
        if l.startswith("<li>") and not inside_list:
            final_html.append("<ul>")
            inside_list = True

        if not l.startswith("<li>") and inside_list:
            final_html.append("</ul>")
            inside_list = False

        final_html.append(l)

    if inside_list:
        final_html.append("</ul>")

    return "\n".join(final_html)


# -------- Input Here --------
print("Enter Markdown text (Press ENTER twice to finish):")
lines = []
while True:
    line = input()
    if line == "":
        break
    lines.append(line)

markdown_text = "\n".join(lines)

html_output = markdown_to_html(markdown_text)
print("\nConverted HTML:\n")
print(html_output)
